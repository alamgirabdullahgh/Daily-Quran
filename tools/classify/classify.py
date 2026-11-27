#!/usr/bin/env python3
"""classify.py — যেকোনো টেক্সটের প্রতিটি অংশ (আয়াত/অনুচ্ছেদ/লাইন) আলাদা করে পড়িয়ে লেবেল করার টুল।

নীতি (কেন এটা AI-র একক ভুল ধরে):
  ১) প্রতিটি অংশ একাধিক স্বাধীন "ভোটার" আলাদা আলাদা পড়ে (আলাদা মডেল/আলাদা প্রম্পট-ধরন)।
  ২) সবাই একমত হলে স্বয়ংক্রিয় গৃহীত; একটিও দ্বিমত বা ভোট-অনুপস্থিত হলে মানুষের কাতারে (queue) যায়।
  ৩) সর্বসম্মত অংশ থেকেও র‍্যান্ডম নমুনা (audit_sample) মানুষকে দেখানো হয়, যাতে "সবাই মিলে একই ভুল"-এর হার মাপা যায়।
  ৪) verify: প্রতিটি অংশ ঠিক একবার, কোনো অংশ বাদ/দ্বিগুণ নয়, মোট সংখ্যা মেলে, কাতার খালি — না হলে ব্যর্থ।
কাজ চলে আপনার API কী-তে (ANTHROPIC_API_KEY), চ্যাটের টোকেনে নয়। শুধু stdlib লাগে।

ব্যবহার:  python3 classify.py <কমান্ড> <প্রজেক্ট-ফোল্ডার> [...]
  init    <dir> <units.jsonl> <config.json>   প্রজেক্ট বানায়
  run     <dir> [--voter নাম] [--limit N]     ভোটারদের চালায় (থামালে আবার চালালে বাকিটা থেকে)
  prior   <dir> <labels.tsv> [--name নাম]     আগের লেবেল (id<TAB>label) আলাদা ভোটার হিসেবে ঢোকায়
  consensus <dir>                              সম্মতি/কাতার/review.html বানায়
  apply   <dir> <decisions.jsonl>             মানুষের সিদ্ধান্ত ঢোকায়
  verify  <dir>                                চূড়ান্ত যাচাই (ব্যর্থ হলে exit 1)
  export  <dir> <out.tsv>                      চূড়ান্ত id<TAB>label
"""
import sys, os, json, glob, time, random, hashlib, urllib.request, urllib.error, html

def jl(path):
    if not os.path.exists(path): return []
    return [json.loads(l) for l in open(path, encoding='utf-8') if l.strip()]

def wl(path, rows):
    with open(path, 'w', encoding='utf-8') as f:
        for r in rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')

def load(d):
    cfg = json.load(open(f'{d}/config.json', encoding='utf-8'))
    units = jl(f'{d}/units.jsonl')
    ids = [u['id'] for u in units]
    assert len(ids) == len(set(ids)), 'units.jsonl-এ একই id একাধিকবার'
    return cfg, units

def votes_of(d):
    out = {}
    for p in sorted(glob.glob(f'{d}/votes/*.jsonl')):
        out[os.path.basename(p)[:-6]] = {r['id']: r for r in jl(p)}
    return out

# ---------- ভোটার ----------
STYLES = {
    'strict': 'প্রতিটি অংশ আলাদা করে পুরো পড়ো এবং নিচের সংজ্ঞা অনুযায়ী লেবেল দাও। সংজ্ঞার বাইরের কিছু ধরে নিয়ো না।',
    'skeptic': 'প্রতিটি অংশের জন্য আগে বিপরীত লেবেলের পক্ষে সবচেয়ে জোরালো যুক্তি মনে মনে ভাবো, তারপর সংজ্ঞা মিলিয়ে সিদ্ধান্ত দাও।',
    'literal': 'শুধু ওই অংশের নিজের শব্দ দেখে সিদ্ধান্ত দাও; আশেপাশের অংশ থেকে অনুমান করো না।',
}

def build_prompt(cfg, batch, before, after, style):
    labels = '\n'.join(f'- {k}: {v}' for k, v in cfg['labels'].items())
    system = (f"{cfg['task']}\n\nলেবেল ও সংজ্ঞা:\n{labels}\n\n{STYLES[style]}\n"
              "শুধু একটি JSON অ্যারে ফেরত দাও, অন্য কিছু নয়: "
              '[{"id":"...","label":"...","reason":"সর্বোচ্চ ১৫ শব্দ"}]। '
              "ইনপুটের প্রতিটি id ঠিক একবার থাকতে হবে; label অবশ্যই উপরের নামগুলোর একটি।")
    ctx = ''
    if style != 'literal' and (before or after):
        ctx = ('প্রসঙ্গ (শুধু বোঝার জন্য, এগুলোর লেবেল দিও না):\n' +
               '\n'.join(f"[{u['id']}] {u['text']}" for u in before + after) + '\n\n')
    body = ctx + 'লেবেল দাও:\n' + '\n'.join(f"[{u['id']}] {u['text']}" for u in batch)
    return system, body

def call_api(model, system, body, key):
    req = urllib.request.Request('https://api.anthropic.com/v1/messages', method='POST',
        headers={'content-type': 'application/json', 'x-api-key': key, 'anthropic-version': '2023-06-01'},
        data=json.dumps({'model': model, 'max_tokens': 4000, 'system': system,
                         'messages': [{'role': 'user', 'content': body}]}).encode())
    with urllib.request.urlopen(req, timeout=180) as r:
        j = json.load(r)
    return ''.join(c.get('text', '') for c in j['content'])

def mock_call(model, batch, cfg):
    labs = list(cfg['labels'])
    out = []
    for u in batch:
        h = int(hashlib.md5((model + u['id']).encode()).hexdigest(), 16)
        out.append({'id': u['id'], 'label': labs[0] if h % 7 else labs[1], 'reason': 'mock'})
    return json.dumps(out)

def parse(text, batch, labels):
    s, e = text.find('['), text.rfind(']')
    arr = json.loads(text[s:e + 1])
    want = {u['id'] for u in batch}
    got = {}
    for r in arr:
        i, l = str(r.get('id')), r.get('label')
        if i in want and l in labels and i not in got:
            got[i] = {'id': i, 'label': l, 'reason': str(r.get('reason', ''))[:200]}
    return got

def cmd_run(d, only=None, limit=None):
    cfg, units = load(d)
    os.makedirs(f'{d}/votes', exist_ok=True)
    key = os.environ.get('ANTHROPIC_API_KEY', '')
    idx = {u['id']: n for n, u in enumerate(units)}
    for v in cfg['voters']:
        if only and v['name'] != only: continue
        path = f"{d}/votes/{v['name']}.jsonl"
        have = {r['id'] for r in jl(path)}
        pend = [u for u in units if u['id'] not in have]
        if limit: pend = pend[:limit]
        n = cfg.get('batch', 15); w = cfg.get('context', 2)
        print(f"[{v['name']}] বাকি {len(pend)}টি")
        mock = v['model'].startswith('mock')
        if not mock and not key: sys.exit('ANTHROPIC_API_KEY সেট করা নেই')
        for k in range(0, len(pend), n):
            batch = pend[k:k + n]
            a, b = idx[batch[0]['id']], idx[batch[-1]['id']]
            before = units[max(0, a - w):a]; after = units[b + 1:b + 1 + w]
            got = {}; todo = batch
            for attempt in range(4):
                try:
                    text = mock_call(v['model'], todo, cfg) if mock else call_api(v['model'], *build_prompt(cfg, todo, before, after, v.get('style', 'strict'))[:2], key)
                    got.update(parse(text, todo, cfg['labels']))
                except (urllib.error.URLError, ValueError, KeyError) as ex:
                    print('  ত্রুটি:', str(ex)[:120]); time.sleep(5 * (attempt + 1))
                todo = [u for u in batch if u['id'] not in got]
                if not todo: break
                print(f'  {len(todo)}টি বাকি, আবার চেষ্টা')
            with open(path, 'a', encoding='utf-8') as f:
                for r in got.values(): f.write(json.dumps(r, ensure_ascii=False) + '\n')
            print(f"  {min(k + n, len(pend))}/{len(pend)} (এই ব্যাচে পাওয়া {len(got)}/{len(batch)})", flush=True)

def cmd_prior(d, tsv, name='prior'):
    cfg, units = load(d)
    ids = {u['id'] for u in units}
    os.makedirs(f'{d}/votes', exist_ok=True)
    rows = []
    for l in open(tsv, encoding='utf-8'):
        if not l.strip(): continue
        i, lab = l.rstrip('\n').split('\t')[:2]
        assert i in ids and lab in cfg['labels'], f'অবৈধ সারি: {l!r}'
        rows.append({'id': i, 'label': lab, 'reason': 'আগের তালিকা'})
    wl(f'{d}/votes/{name}.jsonl', rows); print(len(rows), 'সারি ঢুকেছে →', name)

def decide(d):
    cfg, units = load(d)
    V = votes_of(d)
    hum = {r['id']: r for r in jl(f'{d}/decisions.jsonl')}
    seed = str(cfg.get('seed', 1))
    frac = lambda i: (int(hashlib.md5((seed + i).encode()).hexdigest(), 16) % 100000) / 100000
    need = cfg.get('min_voters', 2)
    final, queue = {}, []
    for u in units:
        i = u['id']; vs = {n: V[n][i] for n in V if i in V[n]}
        labs = {x['label'] for x in vs.values()}
        complete = len(vs) == len(V) and len(vs) >= need
        unanimous = complete and len(labs) == 1
        audit = unanimous and frac(i) < cfg.get('audit_sample', 0.0)  # প্রতিটি id-র নিজস্ব স্থির হ্যাশ, ভোট বদলালেও নমুনা বদলায় না
        if i in hum:
            final[i] = {'id': i, 'label': hum[i]['label'], 'by': 'human',
                        'machine': sorted(labs)[0] if unanimous else None, 'audit': audit}
        elif unanimous and not audit:
            final[i] = {'id': i, 'label': next(iter(labs)), 'by': 'unanimous'}
        else:
            why = 'audit' if audit else ('দ্বিমত' if len(labs) > 1 else 'ভোট অসম্পূর্ণ')
            queue.append({'id': i, 'text': u['text'], 'why': why, 'votes': vs})
    return cfg, units, V, hum, final, queue

def cmd_consensus(d):
    cfg, units, V, hum, final, queue = decide(d)
    wl(f'{d}/final.jsonl', [final[u['id']] for u in units if u['id'] in final])
    wl(f'{d}/queue.jsonl', queue)
    build_review(d, cfg, queue)
    print(f'গৃহীত {len(final)} | মানুষের কাতারে {len(queue)} | মোট {len(units)}')
    print(f'→ {d}/review.html খুলে সিদ্ধান্ত দিন, ডাউনলোড-করা decisions.jsonl-কে apply করুন')

def cmd_apply(d, path):
    cfg, _ = load(d)
    cur = {r['id']: r for r in jl(f'{d}/decisions.jsonl')}
    n = 0
    for r in jl(path):
        assert r['label'] in cfg['labels'], f'অবৈধ লেবেল {r}'
        cur[str(r['id'])] = {'id': str(r['id']), 'label': r['label']}; n += 1
    wl(f'{d}/decisions.jsonl', list(cur.values())); print(n, 'সিদ্ধান্ত যুক্ত')
    cmd_consensus(d)

def cmd_verify(d):
    cfg, units, V, hum, final, queue = decide(d)
    ok = True
    def chk(c, msg):
        nonlocal ok
        print(('✅ ' if c else '❌ ') + msg); ok &= bool(c)
    chk(len(final) == len(units), f'প্রতিটি অংশের চূড়ান্ত লেবেল আছে ({len(final)}/{len(units)})')
    chk(not queue, f'মানুষের কাতার খালি ({len(queue)}টি বাকি)')
    exp = cfg.get('expected_total')
    if exp is not None: chk(len(units) == exp, f'মোট সংখ্যা প্রত্যাশিতের সমান ({len(units)} / {exp})')
    chk(len(V) >= cfg.get('min_voters', 2), f'ভোটার সংখ্যা {len(V)} (ন্যূনতম {cfg.get("min_voters", 2)})')
    cnt = {}
    for f in final.values(): cnt[f['label']] = cnt.get(f['label'], 0) + 1
    chk(sum(cnt.values()) == len(units), 'লেবেল-ভিত্তিক যোগফল = মোট: ' + ', '.join(f'{k} {v}' for k, v in cnt.items()))
    au = [f for f in final.values() if f.get('audit') and f['by'] == 'human']
    if au:
        bad = [f for f in au if f['machine'] != f['label']]
        print(f'ℹ️ অডিট-নমুনা {len(au)}টি, সর্বসম্মত-কিন্তু-ভুল {len(bad)}টি ({100 * len(bad) / len(au):.1f}%)')
        if bad: print('   ভুল ধরা পড়া id:', ', '.join(f['id'] for f in bad[:30]))
        chk(not bad, 'অডিটে সর্বসম্মত-ভুল শূন্য (নইলে ভোটার/প্রম্পট ঠিক করে আবার চালান)')
    else:
        print('ℹ️ অডিট-নমুনা নেই: "সবাই মিলে একই ভুল" মাপা হয়নি (config-এ audit_sample দিন)')
    for n in V:
        agree = sum(1 for i, f in final.items() if i in V[n] and V[n][i]['label'] == f['label'])
        print(f'   ভোটার {n}: চূড়ান্তের সাথে মিল {agree}/{len(V[n])}')
    print('ফল:', 'পাস ✅' if ok else 'ব্যর্থ ❌'); sys.exit(0 if ok else 1)

def cmd_export(d, out):
    cfg, units, V, hum, final, queue = decide(d)
    assert not queue, 'কাতার খালি নয়; আগে সিদ্ধান্ত দিন'
    with open(out, 'w', encoding='utf-8') as f:
        for u in units: f.write(f"{u['id']}\t{final[u['id']]['label']}\n")
    print(out, 'লেখা হয়েছে')

# ---------- মানুষের যাচাই-পাতা ----------
PAGE = '''<!doctype html><html lang="bn"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>যাচাই</title><style>
:root{--bg:#fff;--fg:#111;--mut:#666;--bd:#ccc;--ac:#0a6}@media(prefers-color-scheme:dark){:root{--bg:#161616;--fg:#eee;--mut:#999;--bd:#444;--ac:#3c9}}
body{font-family:system-ui,sans-serif;background:var(--bg);color:var(--fg);max-width:760px;margin:0 auto;padding:16px}
.t{font-size:1.3rem;line-height:2;border:1px solid var(--bd);border-radius:10px;padding:14px;margin:10px 0}
.v{color:var(--mut);font-size:.9rem;margin:3px 0}button{font:inherit;padding:10px 16px;margin:4px;border:1px solid var(--bd);border-radius:8px;background:none;color:var(--fg);cursor:pointer}
button.on{background:var(--ac);color:#fff;border-color:var(--ac)}.bar{color:var(--mut)}</style>
<h2>যাচাই: <span id=n></span></h2><div class=bar id=p></div><div id=c></div>
<p><button id=prev>← আগের</button><button id=next>পরের →</button><button id=dl>decisions.jsonl ডাউনলোড</button></p>
<p class=bar>কীবোর্ড: সংখ্যা-কী = লেবেল, ←/→ = চলাচল</p>
<script>
const Q=__Q__,L=__L__,K='cls_'+__K__;let D={},i=0;
try{D=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
const el=id=>document.getElementById(id);
function save(){try{localStorage.setItem(K,JSON.stringify(D))}catch(e){}}
function show(){const q=Q[i];if(!q){el('c').textContent='কাতার খালি।';return}
 const c=el('c');c.textContent='';const t=document.createElement('div');t.className='t';t.dir='auto';t.textContent='['+q.id+'] '+q.text;c.append(t);
 const w=document.createElement('div');w.className='v';w.textContent='কারণ: '+q.why;c.append(w);
 for(const[n,v]of Object.entries(q.votes)){const d=document.createElement('div');d.className='v';d.textContent=n+' → '+v.label+(v.reason?' ('+v.reason+')':'');c.append(d)}
 Object.keys(L).forEach((l,k)=>{const b=document.createElement('button');b.textContent=(k+1)+'. '+l;b.title=L[l];if(D[q.id]===l)b.className='on';b.onclick=()=>pick(l);c.append(b)});
 const done=Object.keys(D).length;el('n').textContent=(i+1)+' / '+Q.length;el('p').textContent='সিদ্ধান্ত দেওয়া: '+done+' / '+Q.length}
function pick(l){D[Q[i].id]=l;save();if(i<Q.length-1)i++;show()}
el('prev').onclick=()=>{if(i>0)i--;show()};el('next').onclick=()=>{if(i<Q.length-1)i++;show()};
el('dl').onclick=()=>{const s=Object.entries(D).map(([id,label])=>JSON.stringify({id,label})).join('\\n')+'\\n';
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([s],{type:'application/jsonl'}));a.download='decisions.jsonl';a.click()};
addEventListener('keydown',e=>{const ls=Object.keys(L);if(e.key==='ArrowLeft')el('prev').click();else if(e.key==='ArrowRight')el('next').click();else{const k=parseInt(e.key)-1;if(k>=0&&k<ls.length)pick(ls[k])}});
show();
</script></html>'''

def build_review(d, cfg, queue):
    key = hashlib.md5(os.path.abspath(d).encode()).hexdigest()[:8]
    page = (PAGE.replace('__Q__', json.dumps(queue, ensure_ascii=False).replace('</', '<\\/'))
                .replace('__L__', json.dumps(cfg['labels'], ensure_ascii=False))
                .replace('__K__', json.dumps(key)))
    open(f'{d}/review.html', 'w', encoding='utf-8').write(page)

def main():
    a = sys.argv[1:]
    if len(a) < 2: print(__doc__); sys.exit(1)
    c, d = a[0], a[1]
    opt = lambda f, dflt=None: a[a.index(f) + 1] if f in a else dflt
    if c == 'init':
        os.makedirs(d, exist_ok=True)
        import shutil; shutil.copy(a[2], f'{d}/units.jsonl'); shutil.copy(a[3], f'{d}/config.json')
        cfg, units = load(d); print('প্রজেক্ট তৈরি:', len(units), 'অংশ')
    elif c == 'run': cmd_run(d, opt('--voter'), int(opt('--limit')) if opt('--limit') else None)
    elif c == 'prior': cmd_prior(d, a[2], opt('--name', 'prior'))
    elif c == 'consensus': cmd_consensus(d)
    elif c == 'apply': cmd_apply(d, a[2])
    elif c == 'verify': cmd_verify(d)
    elif c == 'export': cmd_export(d, a[2])
    else: print(__doc__); sys.exit(1)

if __name__ == '__main__': main()
