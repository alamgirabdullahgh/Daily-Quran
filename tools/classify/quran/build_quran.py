#!/usr/bin/env python3
# কুরআন-প্রজেক্টের ইনপুট বানায়: units.jsonl (আরবি+বাংলা), prior.tsv (বর্তমান ঘটনা/অঘটনা তালিকা), config.json
# চালানো (রিপোর মূল ফোল্ডার থেকে): python3 tools/classify/quran/build_quran.py
import re, json, os
bn = '০১২৩৪৫৬৭৮৯'
lat = lambda s: ''.join(str(bn.index(c)) if c in bn else c for c in s)
C = {int(k): v['total'] for k, v in json.load(open('tools/novel/audit/surah_counts.json')).items()}
out = 'tools/classify/quran'
cov = set()
for ln in lat(open('quran_events_minified.md', encoding='utf-8').read()).split('\n'):
    m = re.match(r'^(\d+)\. (.*)$', ln)
    if not m: continue
    body = m.group(2).split(' — ', 1)[1] if ' — ' in m.group(2) else ''
    for mm in re.finditer(r'(\d+):(\d+)(?:-(\d+))?', body):
        s, a = int(mm.group(1)), int(mm.group(2)); b = int(mm.group(3) or a)
        for x in range(a, b + 1): cov.add((s, x))
units, prior = [], []
for s in sorted(C):
    ar = json.load(open(f'data/quran-chunks/a/{s}.json', encoding='utf-8'))
    bt = json.load(open(f'data/quran-chunks/b/{s}.json', encoding='utf-8'))
    assert len(ar) == len(bt) == C[s], (s, len(ar), len(bt), C[s])
    for a in range(1, C[s] + 1):
        i = f'{s}:{a}'
        units.append({'id': i, 'text': f'{ar[a-1]} — {bt[a-1]}'})
        prior.append(f"{i}\t{'event' if (s, a) in cov else 'non_event'}")
with open(f'{out}/units.jsonl', 'w', encoding='utf-8') as f:
    for u in units: f.write(json.dumps(u, ensure_ascii=False) + '\n')
open(f'{out}/prior.tsv', 'w', encoding='utf-8').write('\n'.join(prior) + '\n')
cfg = {
  "task": "তুমি কুরআনের প্রতিটি আয়াত আলাদা করে পড়ে শ্রেণিবদ্ধ করছ: আয়াতটি কি কুরআনে বর্ণিত কোনো ঘটনার (বা ঘটনার ইঙ্গিতের) অংশ, নাকি ঘটনা নয়।",
  "labels": {
    "event": "আয়াতে নির্দিষ্ট ঘটনা/কাহিনি বর্ণিত বা ইঙ্গিত করা হয়েছে: নবী-রাসূল ও জাতির ঘটনা, সৃষ্টির সূচনার বিবরণ, নির্দিষ্ট যুদ্ধ/হিজরত/ওহি-নাযিলের ঘটনা, কিয়ামত-জান্নাত-জাহান্নামের দৃশ্য ও কথোপকথন ইত্যাদি। কারো কথা/কাজ/সংলাপ কালানুক্রমিকভাবে বলা হলে ঘটনা। সন্দেহ হলে event।",
    "non_event": "ঘটনা নয়: বিধান, উপদেশ, তাওহীদের যুক্তি, দোয়া, সাধারণ নীতি, সাধারণ আখিরাত-বর্ণনা (কোনো দৃশ্য-কাহিনি ছাড়া), হরফে মুকাত্তাআত, প্রশংসা-স্তুতি ইত্যাদি।"
  },
  "context": 2, "batch": 15, "min_voters": 3, "audit_sample": 0.03, "seed": 7, "expected_total": 6236,
  "voters": [
    {"name": "sonnet_strict", "model": "claude-sonnet-5-5", "style": "strict"},
    {"name": "sonnet_skeptic", "model": "claude-sonnet-5-5", "style": "skeptic"},
    {"name": "opus_strict", "model": "claude-opus-5-5", "style": "strict"}
  ]
}
json.dump(cfg, open(f'{out}/config.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('units', len(units), '| prior event', len(cov), 'non_event', len(units) - len(cov))
