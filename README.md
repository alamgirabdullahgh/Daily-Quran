# Daily Quran

কুরআনের দুটি গবেষণার চূড়ান্ত ফল।

## ১. ঘটনা ও অঘটনার আয়াত
- `quran_events_minified.md`: ২৩১টি ঘটনার সূচি
- `quran_event_verses.md`: ঘটনার ৪,৫৭৬ আয়াত (আরবি + বাংলা)
- `quran_non_event_verses.md`: অঘটনার ১,৬৬০ আয়াত
- `quran_verification_certificate.md`: ৪,৫৭৬ + ১,৬৬০ = ৬,২৩৬ (মোট আয়াতের সঙ্গে মেলে)

## ২. কুরআন-ভিত্তিক উপন্যাস
- `novel/prose/`: ২৩১ অধ্যায়ের গদ্য
- `novel/novel.md`: গদ্য ও আয়াতসহ পূর্ণ বই
- `novel/quran-novel.docx`: একই বই Word ফাইলে

## টুল ও কাজের নিয়ম
- `tools/novel/`: উপন্যাস বানানো ও যাচাই (build, check, overlap, flowcheck, make_docx) এবং `audit/`-এ অধ্যায়-মসৃণ করার অবস্থা
- `tools/audit2/verify_coverage.py` ও `tools/events/split.py`: তালিকা ভাগ করা ও আয়াত-সংখ্যা মেলানো
- `tools/handoff/`, `tools/media/`: কাজের খাতা ও অডিও-ভিডিও সহায়ক
- `data/quran-chunks/`: টুলগুলোর দরকারি আয়াত-ডেটা (আরবি, বাংলা)
- `CLAUDE.md`: কাজের নির্দেশ। সব কাজ এই রিপোতে হয়, যাতে রুকইয়া অ্যাপ আপডেট না হয়।
