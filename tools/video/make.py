#!/usr/bin/env python3
"""উপন্যাসের একটি অধ্যায় থেকে ভিডিও + থাম্বনেল বানায়; --upload দিলে YouTube-এ তোলে।
ব্যবহার: make.py [--chapter N] [--upload] [--sample]   (--sample: ElevenLabs ছাড়া, প্রথম অংশ, নীরব)
env: ELEVENLABS_API_KEY, ELEVENLABS_VOICE_ID(ঐচ্ছিক), YOUTUBE_CLIENT_ID/SECRET/REFRESH_TOKEN, YT_PRIVACY
ছবিতে কোনো মানুষ/নবীর রূপ আঁকা হয় না: শুধু রঙের পটভূমি ও লেখা।"""
import argparse, json, os, re, subprocess as sp, sys, tempfile, urllib.request as ur, urllib.parse as up

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DONE = os.path.join(ROOT, 'video', 'done.txt')
FONT = 'Noto Sans Bengali'
VOICE = os.environ.get('ELEVENLABS_VOICE_ID') or 'JBFqnCBsd6RMkjVDRZzb'
BN = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')

def chapter(n):
    t = open(f'{ROOT}/novel/prose/{n:03d}.md', encoding='utf-8').read()
    return re.sub(r'^#.*$', '', t, flags=re.M).replace('\\"', '"').strip()

def title_of(n):
    for line in open(f'{ROOT}/quran_events_minified.md', encoding='utf-8'):
        m = re.match(str(n).translate(BN) + r'\.\s*(.+?)\s+—', line)
        if m: return m.group(1).strip('* ')
    return 'কুরআনের বর্ণনা'

def chunks(text, limit=260):
    out, cur = [], ''
    for s in re.split(r'(?<=[।?!])\s+', re.sub(r'\s+', ' ', text)):
        if cur and len(cur) + len(s) > limit: out.append(cur); cur = ''
        cur = (cur + ' ' + s).strip()
    return out + ([cur] if cur else [])

def spoken(c):  # রেফারেন্স পর্দায় থাকে, পড়া হয় না
    return re.sub(r'\s+', ' ', re.sub(r'\([০-৯:;,\- ]+\)|[\[\]]', '', c)).strip()

def http(url, data=None, headers={}, method=None):
    return ur.urlopen(ur.Request(url, data=data, headers=headers, method=method), timeout=600)

def run(*a): sp.run(a, check=True)

def dur(f):
    return float(sp.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

def ass(path, w, h, events):
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {w}
PlayResY: {h}
WrapStyle: 0
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: body,{FONT},46,&H00FFFFFF,&H00101010,&H80000000,0,1,2,1,5,110,110,40,1
Style: top,{FONT},34,&H0066D9FF,&H00101010,&H80000000,1,1,2,0,8,60,60,40,1
Style: big,{FONT},104,&H0000E5FF,&H00101010,&H80000000,1,1,5,3,5,70,70,40,1
[Events]
Format: Layer,Start,End,Style,Text
"""
    open(path, 'w', encoding='utf-8').write(head + ''.join(f'Dialogue: 0,0:00:00.00,9:00:00.00,{s},{t}\n' for s, t in events))

def background(w, h): return f'gradients=s={w}x{h}:c0=0x06241f:c1=0x0b3d4a:c2=0x101b33:n=3:speed=0.008:r=25'

def tts(text, out):
    body = json.dumps({'text': text, 'model_id': 'eleven_v3', 'language_code': 'bn'}).encode()
    h = {'xi-api-key': os.environ['ELEVENLABS_API_KEY'], 'Content-Type': 'application/json'}
    open(out, 'wb').write(http(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128', body, h).read())

def make(n, outdir, sample):
    parts, head = chunks(chapter(n)), f'পর্ব {str(n).translate(BN)}: {title_of(n)}'
    if sample: parts = parts[:2]
    clips = []
    for i, c in enumerate(parts):
        a, s, v = (f'{outdir}/{i:03d}.{e}' for e in ('mp3', 'ass', 'mp4'))
        if sample: run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', '5', a)
        else: tts(spoken(c), a)
        ass(s, 1280, 720, [('top', head), ('body', c)])
        run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', background(1280, 720), '-i', a, '-vf', f'ass={s}',
            '-t', f'{dur(a) + 0.4:.2f}', '-af', 'apad', '-c:v', 'libx264', '-preset', 'veryfast', '-pix_fmt', 'yuv420p',
            '-c:a', 'aac', '-ar', '44100', '-ac', '2', v)
        clips.append(v)
    lst = f'{outdir}/list.txt'
    open(lst, 'w').write(''.join(f"file '{c}'\n" for c in clips))
    video, thumb = f'{outdir}/video.mp4', f'{outdir}/thumb.jpg'
    run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', video)
    ass(f'{outdir}/t.ass', 1280, 720, [('top', f'কুরআনের ধারাবাহিক কাহিনি • পর্ব {str(n).translate(BN)}'), ('big', title_of(n))])
    run('ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', background(1280, 720), '-vf', f'ass={outdir}/t.ass', '-frames:v', '1', '-q:v', '3', thumb)
    return video, thumb, head

def upload(video, thumb, title, desc):
    e = os.environ
    form = up.urlencode(dict(client_id=e['YOUTUBE_CLIENT_ID'], client_secret=e['YOUTUBE_CLIENT_SECRET'],
                             refresh_token=e['YOUTUBE_REFRESH_TOKEN'], grant_type='refresh_token')).encode()
    auth = {'Authorization': 'Bearer ' + json.load(http('https://oauth2.googleapis.com/token', form))['access_token']}
    meta = {'snippet': {'title': title[:100], 'description': desc, 'categoryId': '27', 'defaultLanguage': 'bn'},
            'status': {'privacyStatus': e.get('YT_PRIVACY') or 'private', 'selfDeclaredMadeForKids': False, 'containsSyntheticMedia': True}}
    r = http('https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
             json.dumps(meta).encode(), {**auth, 'Content-Type': 'application/json', 'X-Upload-Content-Type': 'video/mp4'})
    vid = json.load(http(r.headers['Location'], open(video, 'rb').read(), {**auth, 'Content-Type': 'video/mp4'}, 'PUT'))['id']
    try:
        http(f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}', open(thumb, 'rb').read(), {**auth, 'Content-Type': 'image/jpeg'})
    except Exception as ex:
        print('থাম্বনেল বসেনি (চ্যানেল ফোন-ভেরিফাই লাগতে পারে):', ex)
    return vid

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--chapter', type=int); p.add_argument('--upload', action='store_true')
    p.add_argument('--sample', action='store_true'); p.add_argument('--out')
    a = p.parse_args()
    done = {int(x.split()[0]) for x in open(DONE)} if os.path.exists(DONE) else set()
    n = a.chapter or next(i for i in range(1, 1000) if i not in done)
    if a.upload and n in done: sys.exit(f'অধ্যায় {n} আগেই তোলা হয়েছে')
    credit = ''
    if not a.sample:
        s = json.load(http('https://api.elevenlabs.io/v1/user/subscription', headers={'xi-api-key': os.environ['ELEVENLABS_API_KEY']}))
        need, left = sum(len(spoken(c)) for c in chunks(chapter(n))), s['character_limit'] - s['character_count']
        if need > left: print(f'ElevenLabs-এ অক্ষর কম: লাগে {need}, আছে {left}। এবার বাদ।'); return
        if s.get('tier') == 'free': credit = ' | elevenlabs.io'
    out = a.out or tempfile.mkdtemp()
    os.makedirs(out, exist_ok=True)
    video, thumb, head = make(n, out, a.sample)
    print(video, thumb, f'{dur(video):.0f}s')
    if a.upload and not a.sample:
        desc = f'{head}\n\nকুরআনের আয়াত-ভিত্তিক ধারাবাহিক বর্ণনা। প্রতিটি কথার সাথে (সূরা:আয়াত) দেওয়া আছে।\nকণ্ঠ: কৃত্রিম (elevenlabs.io)।'
        vid = upload(video, thumb, head[:100 - len(credit)] + credit, desc)
        os.makedirs(os.path.dirname(DONE), exist_ok=True)
        open(DONE, 'a').write(f'{n} {vid}\n')
        print('তোলা হয়েছে: https://youtu.be/' + vid)

if __name__ == '__main__': main()
