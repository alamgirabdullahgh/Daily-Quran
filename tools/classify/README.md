# classify — যেকোনো টেক্সট আলাদা করে পড়িয়ে লেবেল করার টুল

**সত্য কথা:** "কোন আয়াত ঘটনা" একটি বিচার-সাপেক্ষ সিদ্ধান্ত; কোনো প্রোগ্রাম/মডেল এতে নিজে ১০০% গ্যারান্টি দিতে পারে না। এই টুল যা নিশ্চিত করে: **প্রতিটি অংশ হয় সব স্বাধীন ভোটারের সর্বসম্মত, নয়তো মানুষের দেখা সিদ্ধান্ত**, কিছু বাদ/দ্বিগুণ নয়, আর "সবাই মিলে একই ভুল" কত হচ্ছে তা অডিট-নমুনায় মাপা হয়। ১০০%-এর কাছাকাছি যাওয়ার পথ এটাই।

কাজ চলে আপনার API কী-তে (`ANTHROPIC_API_KEY`), চ্যাটের টোকেনে নয়।

## কুরআন (ঘটনা/অঘটনা) — ধাপ
```
python3 tools/classify/quran/build_quran.py                 # ইনপুট (আরবি+বাংলা) ও বর্তমান তালিকা (prior.tsv)
P=work/quran
python3 tools/classify/classify.py init $P tools/classify/quran/units.jsonl tools/classify/quran/config.json
export ANTHROPIC_API_KEY=...
python3 tools/classify/classify.py run $P                   # ৩ ভোটার; থামালে আবার চালালে বাকিটা থেকে
python3 tools/classify/classify.py prior $P tools/classify/quran/prior.tsv   # বর্তমান তালিকাও এক ভোটার
python3 tools/classify/classify.py consensus $P             # সম্মতি + কাতার + $P/review.html
# review.html খুলে কাতারের আয়াতগুলোয় সিদ্ধান্ত দিন → decisions.jsonl ডাউনলোড
python3 tools/classify/classify.py apply $P decisions.jsonl
python3 tools/classify/classify.py verify $P                # পাস না হলে ❌
python3 tools/classify/classify.py export $P final.tsv
```
`verify` পাস মানে: ৬,২৩৬টির প্রতিটির চূড়ান্ত লেবেল আছে, কাতার খালি, অডিটে সর্বসম্মত-ভুল শূন্য।

## অন্য বই/বিষয়ে
`units.jsonl` (প্রতি লাইনে `{"id":"...","text":"..."}`) আর `config.json` (task, labels-এর সংজ্ঞা, voters) বানালেই হলো। একাধিক লেবেল চলে।

## মূল ধারণা
- ভোটার = আলাদা মডেল/আলাদা প্রম্পট-ধরন (`strict`, `skeptic`, `literal`)।
- দ্বিমত বা ভোট-অনুপস্থিত → মানুষের কাতার। `audit_sample` অংশের সর্বসম্মত অংশও মানুষ দেখে (স্থির হ্যাশে নির্বাচিত)।
- অডিটে ভুল ধরা পড়লে সংজ্ঞা/প্রম্পট ঠিক করে আবার চালান।
