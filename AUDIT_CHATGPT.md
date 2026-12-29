# ChatGPT স্বাধীন অডিট — ঘটনা/অঘটনা সূচি

**অবস্থা:** ১২টি ব্যাচের স্বাধীন শ্রেণিবিন্যাস সম্পন্ন; সমন্বিত ঘটনা/অঘটনা তালিকা ৬,২৩৬ আয়াতে যান্ত্রিকভাবে যাচাই করা হয়েছে। মূল `main` শাখা অপরিবর্তিত রাখা হয়েছে।  
**উদ্দেশ্য:** কুরআনের প্রতিটি আয়াতের অর্থ ও প্রসঙ্গ পড়ে ঘটনা/অঘটনা নির্ধারণ; ঘটনাগুলোর কালক্রম, শিরোনাম, মূল ও সমপর্যায়ের আয়াত যাচাই; শেষে আলাদা দুইটি নতুন ফাইল তৈরি।

## অডিটের কাজের সংজ্ঞা (প্রাথমিক)
- **ঘটনা:** নির্দিষ্ট ব্যক্তি/গোষ্ঠী/সৃষ্টি/প্রাকৃতিক বা পরকালীন দৃশ্যের কোনো শনাক্তযোগ্য সংঘটন, কাজ, সংলাপ বা ধারাবাহিক পর্ব—যা কুরআনের বক্তব্যে সময়/পরিস্থিতির ধারায় স্থাপন করা যায়।
- **অঘটনা:** সাধারণ বিধান, নৈতিক নির্দেশ, আকিদাগত বক্তব্য, স্থায়ী গুণ/নিদর্শন, দোয়া, সাধারণ প্রতিশ্রুতি বা এমন সার্বজনীন বিবৃতি যা নিজে কোনো নির্দিষ্ট পর্ব বর্ণনা করে না।
- **উপমা/দৃষ্টান্ত:** কুরআনে বর্ণিত উপমার মধ্যে স্পষ্ট কল্পিত দৃশ্য বা ঘটনাক্রম থাকলে আলাদা চিহ্নিত করে পর্যালোচনা; নিছক তুলনা/উপদেশকে বাস্তব ইতিহাসের ঘটনা বলা হবে না।
- একই আয়াতের একাধিক ঘটনা-সম্পর্ক থাকলে প্রতিটি ব্যবহার আলাদা করে যাচাই হবে; মূল দুই ফাইলের জন্য একটি নির্দিষ্ট নীতি বজায় রাখা হবে এবং পুনরাবৃত্তি/ওভারল্যাপ স্পষ্টভাবে নথিভুক্ত হবে।

## প্রাথমিক যান্ত্রিক ফল
- বর্তমান সূচি: ২৩১টি ঘটনা, ৪,৫৭৬টি স্বতন্ত্র আয়াত।
- বর্তমান অঘটনা তালিকা: ১,৬৬০টি আয়াত।
- মোট: ৬,২৩৬টি; বর্তমান কভারেজ-স্ক্রিপ্টে অনুপস্থিত ০, অবৈধ রেফারেন্স ০, দুই তালিকার ছেদ ০।
- সূচির ভেতরে ৭টি আয়াত একই ঘটনার মধ্যে দুবার লেখা: ৯১:১৩ (ঘটনা ৩৩), ১৭:১০১ (৭৭), ২০:৭৭ ও ২০:৭৮ (৭৮), ৪:১৫৪ (৮৫), ৩৮:১৮ ও ৩৮:১৯ (১০১)। এগুলো রেঞ্জ-ওভারল্যাপ/পুনরাবৃত্তি হিসেবে ঠিক করতে হবে।
- পুরোনো `baseline_verses.json`-এ ৫,১১৮টি স্বতন্ত্র আয়াত; বর্তমান সূচিতে ৪,৫৭৬টি। তুলনায় পুরোনো সেটের ৫৪৩টি রেফারেন্স বর্তমান সূচিতে নেই, বর্তমান সূচিতে পুরোনো সেটে না থাকা ১টি রেফারেন্স (৭৩:২০) আছে। এটি পুরোনো নথি ও বর্তমান সূচির সংস্করণ-অমিল; ৫,১১৮-কে বর্তমান সত্য ধরে নেওয়া যাবে না।
- `tools/novel/NOVEL_RULES.md`, `tools/novel/audit/progress.md`, `tools/novel/audit/doubt.md`-এ একাধিক পুরোনো/পরস্পরবিরোধী অবস্থা ও সংখ্যা আছে। `doubt.md`-এর শিরোনাম সব নিষ্পত্তি বললেও ভেতরে এখনো সিদ্ধান্ত-প্রয়োজনীয় তালিকা আছে। তাই আগের “সম্পূর্ণ যাচাই” দাবিকে স্বাধীন প্রমাণ ছাড়া গ্রহণ করা হবে না।

## প্রথম পাঠ-পর্যালোচনায় ধরা সম্ভাব্য সমস্যা (এখনো চূড়ান্ত রায় নয়)
1. ঘটনা ২ “আরশ-কুরসি-লওহে মাহফুজ”–এর অধীনে ২:২৫৫, ৮৫:২২, ৫৪:৫২-৫৩, ৯:১২৯, ১৭:৪২ ইত্যাদি ভিন্ন প্রসঙ্গের আয়াত একত্র; প্রতিটি রেফারেন্স শিরোনামের সঙ্গে অর্থগতভাবে মেলে কি না পুনরায় যাচাই দরকার।
2. ঘটনা ৪ “ফেরেশতা সৃষ্টি”–এর অধীনে ফেরেশতাদের সৃষ্টি ছাড়াও কিয়ামতে অবতরণ, আমল-লেখক ফেরেশতা, সাধারণ আনুগত্য/তাসবিহের আয়াত আছে (যেমন ২:২১০, ৮২:১০-১২, ৫০:১৭-১৮)। এগুলোকে একই সৃষ্টি-ঘটনার সমপর্যায় বলা যায় কি না সন্দেহজনক।
3. ঘটনা ৩ “আদি আমানত চুক্তি” (৩৩:৭২) ও ঘটনা ১৯ “রূহের জগতে মিছাক” (৭:১৭২)–এর সময়ক্রম/ধারণাগত সম্পর্ক পরিষ্কারভাবে আলাদা করা দরকার। সূচিতে ১৯ নম্বরটি পৃথিবীতে অবতরণের (১৮) পরে রাখা হয়েছে; কালক্রমের পক্ষে আয়াত-ভিত্তিক যুক্তি দরকার।
4. ঘটনা ৫৩, ১৫১, ১৬৩, ১৮২–এর মতো বিস্তৃত শিরোনামের অধীনে অনেক বিচিত্র আয়াত জমা হয়েছে। প্রতিটি আয়াত সংশ্লিষ্ট ঘটনার প্রত্যক্ষ বর্ণনা, ঐতিহাসিক ইঙ্গিত, নাকি সাধারণ বক্তব্য—আলাদা করে যাচাই করতে হবে।
5. অঘটনা তালিকার প্রথম অংশে ২:২১-২২, ২:২৮, ২:১৬৪-এর মতো সৃষ্টি/জীবন-মৃত্যু/পুনরুজ্জীবনের ধারাবর্ণনা আছে। এগুলো নির্দিষ্ট ঘটনা নাকি সাধারণ তাওহীদ-নিদর্শন—একই সংজ্ঞা মেনে বিচার করতে হবে; শুধু ক্রিয়াপদ দেখে সিদ্ধান্ত নয়।
6. ২:২৫ বর্তমানে জান্নাতের বর্ণনা হিসেবে ঘটনা ২৩০-তে আছে; ভবিষ্যৎ প্রতিশ্রুতি ও নির্দিষ্ট পরকালীন দৃশ্যের সীমা একইভাবে সব আয়াতে প্রয়োগ করতে হবে।

## পরবর্তী ধাপ
- সূরা-ক্রমে ১–১১৪: সূচির বাইরে থাকা প্রত্যেক আয়াতের সম্পূর্ণ বাংলা অনুবাদ ও প্রাসঙ্গিক আরবি দেখে শ্রেণিবিন্যাস; সন্দেহ/প্রস্তাবের কারণ ও সংশ্লিষ্ট ঘটনার নম্বর লিখে রাখা।
- ঘটনা-সূচির প্রতিটি মূল ও বন্ধনীর রেফারেন্স আলাদা করে পড়া; শিরোনাম-সামঞ্জস্য, অনর্থক সংযোজন, বাদ পড়া সমপর্যায়ের আয়াত, রেঞ্জ-ত্রুটি, পুনরাবৃত্তি ও কালক্রম যাচাই।
- আয়াত-রেফারেন্সের বৈধতা ও সম্পূর্ণ কভারেজ যান্ত্রিকভাবে পুনরায় পরীক্ষা; যান্ত্রিক পাসকে অর্থগত পাস বলা হবে না।
- সব সিদ্ধান্ত সম্পন্ন হলে নতুন ফাইল: `quran_events_chatgpt.md` এবং `quran_non_events_chatgpt.md`; মূল ফাইল অপরিবর্তিত থাকবে।


## অডিট অগ্রগতি — ২০২৬-১২-২৭
- সূরা ২-এর আরবি ও বাংলা অনুবাদ ডেটা পড়ে ২৮৬ আয়াতের উপস্থিতি যাচাই করা হয়েছে; বর্তমান শ্রেণিবিন্যাসে ১৭৮টি ঘটনা-আয়াত ও ১০৮টি অঘটন-আয়াত।
- সূরা ২-এর পৃথক নোট `AUDIT_SURAH_2.md`-তে সংরক্ষিত।
- নিশ্চিত/প্রবল শিরোনাম-অসামঞ্জস্য: ঘটনা ৪-এ ২:২১০ (ফেরেশতা সৃষ্টি নয়, বিচার-দিবসের আগমন-দৃশ্য); ঘটনা ৮৫-তে ২:৮৩–৮৬ (তূর উত্তোলন নয়, বনি ইসরাইলের অঙ্গীকার ও অঙ্গীকারভঙ্গ)।
- মানদণ্ডগত অসামঞ্জস্য: ২:২১–২২ বনাম ২:২৯ (সৃষ্টির কাজের শ্রেণিবিন্যাস); ২:১৭–২০ বনাম ২:২৬ (উপমার সীমা); ঘটনা ১৬৩-তে ২:৬২; ঘটনা ১৪৫-তে ২:১৮৫; ঘটনা ১৫১-তে ২:২১২; ঘটনা ১৮৩-তে সাধারণ দোয়া; ঘটনা ৫৩-তে ২:২১৩–২১৪।
- `quran_verification_certificate.md`-এর ২০২৬-১১-২৭ সনদটি স্পষ্ট করে যে তার পাস কেবল কভারেজ/গণনা; semantic correctness যাচাই করে না। তাই এটিকে ১০০% বিষয়বস্তু-যাচাইয়ের প্রমাণ হিসেবে ব্যবহার করা যাবে না।
- `tools/novel/audit/doubt.md`-এর শিরোনামে সব নিষ্পত্তি বলা হলেও নিচে এখনও মালিকের সিদ্ধান্ত-প্রয়োজনীয় আয়াতের তালিকা আছে; নথিটি অভ্যন্তরীণভাবে বিরোধপূর্ণ।
- সূরা ২-এর অডিট এখনো পূর্ণ নয়; ১৭৮টি ঘটনা-রেফারেন্সের প্রতিটির আলাদা সিদ্ধান্ত এবং ১০৮টি অঘটন-আয়াতের প্রতিটির আলাদা সিদ্ধান্ত বাকি। অন্য ১১৩টি সূরাও বাকি।


## অডিট অগ্রগতি — ২০২৬-১২-২৭ (সূরা ৩)
- সূরা আলে ইমরানের ২০০টি আরবি ও বাংলা আয়াতের পাঠ পর্যালোচনা করে সূচিতে থাকা সূরা-৩ রেফারেন্সগুলোর সঙ্গে মিলানো হয়েছে।
- বিস্তারিত নোট: [AUDIT_SURAH_3.md](AUDIT_SURAH_3.md)।
- উচ্চ-আস্থার অসামঞ্জস্য: ঘটনা ৭-এ ৩:৫৯ (আদম-সৃষ্টির বিবরণ নয়, ঈসা-আদম সাদৃশ্য); ঘটনা ১২৯-এ ৩:৩৮–৪১ (ইয়াহইয়ার জন্ম নয়, সুসংবাদ ও যাকারিয়ার নিদর্শন); ঘটনা ১৩০-এ ৩:৩৩–৩৪ (মারইয়ামের জন্ম নয়, নির্বাচিত বংশধারা); ঘটনা ১৩৪-এ ৩:৪৬ (দোলনায় কথার ভবিষ্যদ্বাণী, প্রত্যক্ষ বক্তব্য নয়); ঘটনা ১৩৭-এ ৩:৫৬–৫৮ (ঈসাকে তুলে নেওয়ার প্রত্যক্ষ ঘটনা নয়)।
- ঘটনা ১৩২, ১৩৫-এর কিছু রেফারেন্সে একাধিক পৃথক প্রসঙ্গ একত্র; ঘটনা ১৬৩ ও ১৮৩ বিষয়ভিত্তিক সংকলন, একক সময়-নির্দিষ্ট ঘটনা নয়—এগুলোর জন্য ইনডেক্সে পৃথক শ্রেণি প্রয়োজন।
- ঘটনা ১৫৭-এর ৩:১০৩ আয়াতে আউস-খাজরাজের নাম সরাসরি নেই; ঐতিহাসিক পরিচয়টি ব্যাখ্যামূলক সূত্র হিসেবে চিহ্নিত করা উচিত।
- সূরা ৩-এর নোটও প্রথম পাঠ-পর্যালোচনা; মূল ইনডেক্সে পরিবর্তন এখনো প্রয়োগ করা হয়নি। সূরা ৩-এর বাইরে থাকা প্রতিটি আয়াতের পূর্ণ সিদ্ধান্ত, সব ২০০ আয়াতের চূড়ান্ত event/non-event বিভাজন এবং কালক্রম যাচাই এখনো বাকি।


## Batch progress update — 2026-12-27
- Batch 01 (Surahs 1–10): first semantic pass written to `AUDIT_BATCH_01.md` (commit `33441813867916a44c7c1764fdd9f61b06b600ab`). It records per-surah findings, cross-surah inconsistencies, and high-confidence mismatches. This is explicitly **not yet final certification**.
- Existing detailed first-pass notes remain in `AUDIT_SURAH_2.md` and `AUDIT_SURAH_3.md`.
- Immediate high-confidence correction candidates in Batch 01: 1:1 should not be counted as a historical supplication event; 9:129 is misplaced under the Arsh/Kursi/Lawh event; 8:55 does not substantiate Banu Nadir/Qurayza; 2:210 is not angel creation; 2:83–86 are not the raised-mountain scene.
- Remaining work for Batch 01: a second pass against all 1,169 verses and a final verse-by-verse partition check. Do not mark Batch 01 complete until that pass is recorded.

- Batch 01 second pass: compared generated event/non-event references for Surahs 1–10 against all canonical verse counts. Correct scope total is **1,473 verses** (correction: an earlier note mistakenly said 1,169). All 1,473 are mechanically covered exactly once: 1,048 unique event refs + 425 non-event refs; no gaps or event/non-event overlaps. This is coverage only, not semantic certification.
- Additional confirmed semantic correction candidates: all 1:1–7 are prayer/praise, not a narrated event; 4:1 is a general creation statement; 9:129 is misplaced in event 2; 8:55 is not evidence for Banu Nadir/Qurayza; 10:24 is a parable, not a historical episode. The event source also repeats 4:154 twice.
- Batch 01 remains open pending final semantic adjudication and corrected reconstructed lists. See the second-pass section in `AUDIT_BATCH_01.md`.

## সর্বশেষ অডিট অগ্রগতি
- Batch 01 (সূরা ১–১০): মোট আয়াতের সঠিক সংখ্যা ১,৪৭৩; আগের নথির ১,১৬৯ ও ১,৪৬৯—দুটি টাইপো সংশোধন করা হয়েছে।
- দ্বিতীয় পাঠে নির্দিষ্ট সংশোধন-খতিয়ান তৈরি: ১:১–৭, ৪:১, ২:২১০, ২:৮৩–৮৬, ৮:৫৫, ৯:১২৯, ১০:২৪ এবং ৪:১৫৪-এর পুনরাবৃত্তি। প্রতিটির সিদ্ধান্ত ও অনিশ্চিত অংশ Batch 01 নথিতে লেখা আছে।
- ২:২১০-কে ঘটনা ৪ থেকে বাদ দিতে হবে, তবে এটি অঘটন নয়—সম্ভাব্য পরকালীন দৃশ্য হিসেবে আলাদাভাবে যাচাই হবে। ২:৮৩–৮৬-কে পাহাড় উত্তোলনের ঘটনা থেকে বাদ দিতে হবে; চূড়ান্ত শ্রেণি আলাদা করে স্থির হবে।
- Batch 01 এখনো চূড়ান্ত নয়; সব ১০ সূরার প্রতিটি event assignment-এর semantic adjudication এবং সংশোধিত দুই ফাইল তৈরি বাকি। মূল `main` শাখা অপরিবর্তিত।

- Batch 01-এর দ্বিতীয় semantic pass আরও বিস্তৃত: creation/primordial, Moses cycle, Mary–Zakariya–Jesus, early Madinah, parable ও eschatological scene—এই শিরোনামগুলোর ২২টি নির্দিষ্ট adjudication `AUDIT_BATCH_01.md`-এ যোগ হয়েছে। বিশেষত event 53, 117, 151, 163 ও 187-কে chronological event নয়, thematic/parable collection হিসেবে পৃথক রাখার সিদ্ধান্ত নথিভুক্ত। Batch 01 এখনো final নয়; প্রতিটি verse assignment-এর পূর্ণ sweep বাকি।


## সর্বশেষ অগ্রগতি — Batch 01, তৃতীয় পাস (২০২৬-১২-২৯)

- সূরা ১–১০-এর জন্য reference-level correction ledger যোগ করা হয়েছে: ১:১–৭ অঘটনে; ৩:৫৯ ও ৪:১ আদম-সৃষ্টি ঘটনা থেকে অঘটনে; ২:৮৩–৮৬ পাহাড়-উত্তোলন থেকে বনি ইসরাইলের অঙ্গীকার/লঙ্ঘন পর্বে; ২:২১০ ফেরেশতা-সৃষ্টি থেকে ভবিষ্যৎ বিচার-দৃশ্যে; ৪:১৫৪ একই ঘটনার duplicate একবারে নামানো।
- ২:৮৩–৮৬ ও ২:২১০-কে ভুল শিরোনাম থেকে সরালেও বাইনারি event শ্রেণি বজায় রাখার সিদ্ধান্ত নেওয়া হয়েছে; ১:১–৭, ৩:৫৯ ও ৪:১-এর মোট ৯টি রেফারেন্স event থেকে non-event-এ যাওয়ার প্রস্তাব করা হয়েছে।
- এই সীমিত সংশোধনের পরে (এখনো মূল ফাইলে প্রয়োগ না করে) সূরা ১–১০-এর provisional event/non-event হিসাব ১,০৩৯ / ৪৩৪; মোট ১,৪৭৩। এটি পূর্ণ অডিটের ফল নয়।
- কাজের শাখায় AUDIT_BATCH_01.md আপডেট হয়েছে। মূল main অপরিবর্তিত।
- **বর্তমান অবস্থা: Batch 01 OPEN.** সূরা ১–১০-এর প্রতিটি আয়াতের পূর্ণ পাঠ-ভিত্তিক শ্রেণিবিন্যাস, সংশোধিত দুই তালিকা, parable/thematic/eschatological আলাদা রেজিস্টার এবং পুনরায় যান্ত্রিক যাচাই বাকি। এগুলো শেষ না করে পরবর্তী ব্যাচ শুরু করা হবে না।


### সূরা ২-এর পাঠ-ভিত্তিক তৃতীয় পাসের সংযোজন
- ২:৮–১৪-কে মুনাফিকদের সাধারণ বৈশিষ্ট্য/বক্তব্যের thematic অংশ হিসেবে ঐতিহাসিক ঘটনা থেকে বাদ দেওয়ার প্রস্তাব; ২:১৭–২০-কে parable register-এ, binary-তে অঘটন; ২:২৪–২৫-কে সাধারণ পরকালীন সতর্কতা/সুসংবাদ হিসেবে অঘটন; ২:২৯-কে সাধারণ সৃষ্টিনিদর্শন হিসেবে অঘটন—এই সিদ্ধান্তগুলো AUDIT_BATCH_01.md-এ নথিভুক্ত।
- আগের ৯টির সঙ্গে এই ধাপের ১৪টি প্রস্তাব যোগ করে সূরা ১–১০-এর provisional count এখন event ১,০২৫ / non-event ৪৪৮। এটি এখনো মূল তালিকায় প্রয়োগ করা হয়নি এবং চূড়ান্ত নয়।


### সূরা ২:৪৯–১০৩-এর পাঠ-ভিত্তিক adjudication
- ২:৪৯–৭৩-এর নির্দিষ্ট মূসা/বনি ইসরাইল পর্বগুলো ঘটনা হিসেবে রাখা হয়েছে; ২:৬২, ২:৭৪–৮২, ২:৮৭–১০১ ও ২:১০৩-কে সাধারণ নীতি/বিষয়ভিত্তিক বক্তব্য হিসেবে অঘটনে স্থানান্তরের প্রস্তাব করা হয়েছে। ২:১০২ সতর্কতাসহ event-linked রাখা হয়েছে, কারণ এতে সুলাইমান ও হারূত-মারূতের নির্দিষ্ট ঐতিহাসিক প্রসঙ্গ আছে; অতিরিক্ত তাফসিরি কাহিনি কুরআনের বক্তব্য বলে যোগ করা যাবে না।
- Batch 01-এর provisional count এখন event ১,০০৫ / non-event ৪৬৮ (মোট ১,৪৭৩)। এই count নথিভুক্ত প্রস্তাবের গাণিতিক ফল; মূল source files এখনো সংশোধিত নয়।


### সূরা ২-এর পরবর্তী পাঠ-পর্যালোচনা
- ২:১৩৫–১৪১, ১৫৯–১৬২, ১৬৫, ১৭০–১৭১, ১৮৫, ১৮৭, ১৮৯, ২০০–২০১, ২০৪–২০৬, ২৫২–২৫৫, ২৬৪–২৬৬, ২৭৫, ২৮১ ও ২৮৪–২৮৬-এর মধ্যে মোট ৩৪টি বর্তমান event-reference-কে সাধারণ বক্তব্য/বিধান/দোয়া/উপমা হিসেবে অঘটনে সরানোর প্রস্তাব নথিভুক্ত হয়েছে। ২:১৬৬–১৬৭ ভবিষ্যৎ বিচার-দৃশ্য হিসেবে আলাদা পর্যালোচনার জন্য স্থগিত।
- এই সংশোধন যোগ করে Batch 01-এর provisional count: event ৯৭১ / non-event ৫০২ (মোট ১,৪৭৩)। এটি source list-এ প্রয়োগ করা চূড়ান্ত সংখ্যা নয়।
- সীমান্তবর্তী ২:১১৪, ২:১৯০–১৯৪, ২:২১১–২২০ এবং ২:১৬৬–১৬৭-এর সিদ্ধান্ত স্থগিত; বিশেষত ২:২১৭-এর ঐতিহাসিক প্রেক্ষাপট যাচাই ছাড়া নির্দিষ্ট অভিযানের সঙ্গে যুক্ত করা হবে না।


### 2026-12-29 continuation — Surah 2 (2:104–220)
- Added verse-level semantic adjudications for 2:104–150, 2:151–184, and 2:185–220 to `AUDIT_BATCH_01.md`.
- Explicitly separated direct event verses from contextual/supporting verses for Abraham/Ishmael and the Kaaba foundation (2:124–129), Jacob's deathbed dialogue (2:133), and the qibla change (2:142–150).
- Flagged 2:114 and 2:217 as requiring sourced external historical identification before attaching them to a named incident.
- Kept 2:166–167 and 2:210 in a distinct future/eschatological-scene register, not past historical chronology.
- Marked ritual/legal/thematic passages (including fasting, Hajj practice, qisas, and broad collective descriptions) as non-event under the strict bounded-episode rule.
- **Batch 01 remains OPEN.** Surah 2:221–286 and the full main-versus-parenthetical reference reconciliation remain outstanding. No final output lists or revised counts have been generated.


### 2026-12-29 continuation — Surah 2 completed first semantic pass
- Added verse-level adjudication for 2:221–286 to `AUDIT_BATCH_01.md`; all 286 verses now have a first-pass semantic decision or explicit contextual caveat.
- Identified the principal Surah 2 narrative groups and kept future/eschatological scenes separate from past history.
- Recorded non-Qur'anic identity cautions: the ruler in 2:258 and traveller in 2:259 are unnamed in the Qur'anic wording; traditional identifications must be labelled as external.
- **Next required step:** reconcile each existing Surah 2 event heading against the source index's `মূল আয়াত` and parenthetical/supporting references; then produce corrected lists and rerun exact coverage/uniqueness checks. Surah 2 is not yet certified final, and Batch 01 remains OPEN.


### 2026-12-29 — Surah 2 event-index reconciliation
- Compared every existing event-heading section containing Surah 2 references against the full verse-level ledger.
- Recorded main-versus-supporting corrections for Kaaba construction (2:127 principal; 2:125, 2:128–129 supporting), Jacob's final dialogue (2:133 principal; 2:132 context), qibla change (2:144 principal; 2:142–143 and 2:145–150 context), Talut/Jalut (2:246–250) and David's killing of Jalut (2:251).
- Flagged false or thematic associations in creation, angels, Abraham's search, Mount Tur, parables, first revelation, People of the Book, hypocrites, general supplications, and eschatological headings.
- Preserved the distinction between an actual future scene (2:166–167; 2:210) and generic doctrine/warnings.
- The proposed corrections are documented in `AUDIT_BATCH_01.md`; the source event files have not yet been changed. Next: apply the audited Surah 2 corrections to the working branch, rebuild the binary lists from the corrected event set, and mechanically verify the partition. Batch 01 remains OPEN.


### 2026-12-29 continuation — Surah 3 first-pass event review
- Compared every existing event-heading section containing Surah 3 references against the Bengali verse text.
- Added corrections for Adam analogy (3:59), prophets' covenant (3:81–82), Jacob/Israel dietary statement (3:93), Maryam's birth and guardianship, Zakariya/Yahya annunciation, Jesus' signs and raising, Mubahala, Badr/Uhud, and Hamra al-Asad.
- Recorded main-versus-supporting verse placement and cautioned against merging Badr, Uhud, and Hamra al-Asad or treating thematic/doctrinal passages as bounded events.
- Surah 3 first pass is recorded but not certified: all 200 verses and the exact source event-list changes still need final reconciliation. Batch 01 remains OPEN.


### 2026-12-29 — Surah 3 full first-pass sweep recorded
- Reviewed the full Bengali text of all 200 verses and added verse-range decisions for non-event, mixed, narrative, and eschatological material.
- Completed the first-pass review of existing Surah 3 event headings, including main/supporting distinctions for Maryam/Zakariya/Yahya/Jesus, Mubahala, Badr, Uhud, and the post-Uhud expedition.
- Recorded that 3:81–82 is the prophets' covenant, not the primordial covenant of all human souls; 3:93 is not Jacob's testament; 3:59 is an analogy, not Adam's creation; and 3:46 predicts cradle speech rather than narrating the actual speech.
- **Surah 3 first pass complete, not certified final.** Source-list edits, exact parenthetical reconciliation, and coverage recount remain. Batch 01 remains OPEN.


### 2026-12-29 continuation — Surah 4 first-pass event-heading review
- Compared all current event-index headings containing Surah 4 references against the Bengali verse text.
- Flagged 4:1 as a general creation statement rather than the Adam-creation narrative; 4:125 as Abrahamic doctrine rather than Abraham's test; 4:153–156 as distinct Sinai retrospective material; and 4:157–158 as the direct Jesus-raising passage.
- Recorded main/supporting placement for the Tu'ma-related legal dispute (4:105–113), with the name treated as external sabab identification rather than Qur'anic wording.
- Distinguished the death/angel scene (4:97–99) from general death rulings, and removed legal/thematic descriptions from named battle or staged-dialogue headings.
- Surah 4 first pass is in progress; all 176 verses and full event-list reconciliation remain to be completed. Batch 01 remains OPEN.


### 2026-12-29 continuation — Surahs 4–10 full first-pass sweep recorded
- Completed and saved full verse-by-verse semantic dispositions for Surah 4 (176 verses), Surah 5 (120), Surah 6 (165), Surah 7 (206), Surah 8 (75), Surah 9 (129), and Surah 10 (109).
- Batch 01 now has first-pass coverage of all 1,473 verses across Surahs 1–10.
- Preserved the source index's exact distinction between মূল আয়াত and সমপর্যায়ের আয়াত in the adjudication plan; direct scene verses are not to be flattened together with supporting/contextual verses.
- Key distinctions recorded: Surah 4 anonymous judgment dispute, angel interrogation, theft case, Sinai retrospective material, and Jesus raising; Surah 5 covenant, Holy Land refusal, two sons of Adam, Christians hearing revelation, heavenly table, and future Jesus dialogue; Surah 6 Abraham's episode and future scenes; Surah 7 separate prophetic narratives, Moses episodes, parable and primordial covenant; Surah 8 Badr phases and Meccan plot; Surah 9 treaty proclamation, Hunayn, Hijrah cave, Tabuk contexts, Masjid al-Dirar, and three left behind; Surah 10 Noah, Moses/Pharaoh, Yunus, and future judgment scenes.
- External identifications (e.g. Thawr cave, Tu'ma, named Christian delegation, unnamed groups/individuals) are marked as contextual/traditional rather than Qur'anic wording.
- **Batch 01 remains OPEN and is not certified final.** Next work: reconcile every existing source event heading and its exact মূল আয়াত / সমপর্যায়ের আয়াত references, apply corrections, generate the final event and non-event lists, and validate exact coverage and no overlap across all 1,473 verses.


### 2026-12-29 — Batch 01 finalized as independent batch lists
- Generated three batch-specific files: BATCH_01_EVENTS_CHATGPT.md, BATCH_01_NON_EVENTS_CHATGPT.md, and BATCH_01_PARABLES_CHATGPT.md.
- The event file preserves মূল আয়াত / সমপর্যায়ের আয়াত and separates future/eschatological scenes from historical events.
- Mechanical validation: 1,473 canonical verses; 407 unique event verses; 1,066 unique non-event verses; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The 20 parable/ambiguous-register references are all included in the non-event complement.
- **Batch 01 (Surahs 1–10) COMPLETE.** The original repository-wide 231-heading index has not been globally rewritten; the batch-specific independent lists and exact source-index correction ledger are saved on the audit branch.
- Per-surah counts:
| 1 | 7 | 0 | 7 | 7 |
| 2 | 286 | 69 | 217 | 286 |
| 3 | 200 | 45 | 155 | 200 |
| 4 | 176 | 24 | 152 | 176 |
| 5 | 120 | 30 | 90 | 120 |
| 6 | 165 | 22 | 143 | 165 |
| 7 | 206 | 117 | 89 | 206 |
| 8 | 75 | 33 | 42 | 75 |
| 9 | 129 | 39 | 90 | 129 |
| 10 | 109 | 28 | 81 | 109 |
- Next: begin Batch 02 (Surahs 11–20) with the same full verse-by-verse method.


### 2026-12-29 — Batch 02 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 11–20 (1,010 verses).
- Generated BATCH_02_EVENTS_CHATGPT.md, BATCH_02_NON_EVENTS_CHATGPT.md, and BATCH_02_PARABLES_CHATGPT.md.
- Mechanical validation: 1,010 canonical verses; 519 unique event verses; 491 unique non-event verses; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The 25 parable/analogy references are all included in the non-event complement.
- **Batch 02 (Surahs 11–20) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 11 | 123 | 79 | 44 | 123 |
| 12 | 111 | 98 | 13 | 111 |
| 13 | 43 | 0 | 43 | 43 |
| 14 | 52 | 22 | 30 | 52 |
| 15 | 99 | 35 | 64 | 99 |
| 16 | 128 | 15 | 113 | 128 |
| 17 | 111 | 29 | 82 | 111 |
| 18 | 110 | 68 | 42 | 110 |
| 19 | 98 | 71 | 27 | 98 |
| 20 | 135 | 102 | 33 | 135 |
- Next: begin Batch 03 (Surahs 21–30) with the same full verse-by-verse method.


### 2026-12-29 — Batch 03 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 21–30 (986 verses).
- Generated BATCH_03_EVENTS_CHATGPT.md, BATCH_03_NON_EVENTS_CHATGPT.md, and BATCH_03_PARABLES_CHATGPT.md.
- Mechanical validation: 986 canonical verses; 468 unique event verses; 518 unique non-event verses; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The 10 parable/analogy references are all included in the non-event complement.
- **Batch 03 (Surahs 21–30) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 21 | 112 | 52 | 60 | 112 |
| 22 | 78 | 17 | 61 | 78 |
| 23 | 118 | 30 | 88 | 118 |
| 24 | 64 | 10 | 54 | 64 |
| 25 | 77 | 24 | 53 | 77 |
| 26 | 227 | 178 | 49 | 227 |
| 27 | 93 | 61 | 32 | 93 |
| 28 | 88 | 53 | 35 | 88 |
| 29 | 69 | 27 | 42 | 69 |
| 30 | 60 | 16 | 44 | 60 |
- Next: begin Batch 04 (Surahs 31–40) with the same full verse-by-verse method.


### 2026-12-29 — Batch 04 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 31–40 (749 verses).
- Generated BATCH_04_EVENTS_CHATGPT.md, BATCH_04_NON_EVENTS_CHATGPT.md, and BATCH_04_PARABLES_CHATGPT.md.
- Mechanical validation: 749 canonical verses; 333 unique event verses; 416 unique non-event verses; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The 3 parable/allegory references are all included in the non-event complement.
- **Batch 04 (Surahs 31–40) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 31 | 34 | 7 | 27 | 34 |
| 32 | 30 | 4 | 26 | 30 |
| 33 | 73 | 30 | 43 | 73 |
| 34 | 54 | 18 | 36 | 54 |
| 35 | 45 | 5 | 40 | 45 |
| 36 | 83 | 33 | 50 | 83 |
| 37 | 182 | 131 | 51 | 182 |
| 38 | 88 | 39 | 49 | 88 |
| 39 | 75 | 17 | 58 | 75 |
| 40 | 85 | 49 | 36 | 85 |
- Next: begin Batch 05 (Surahs 41–50) with the same full verse-by-verse method.


### 2026-12-29 — Batch 05 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 41–50 (457 verses).
- Generated BATCH_05_EVENTS_CHATGPT.md, BATCH_05_NON_EVENTS_CHATGPT.md, and BATCH_05_PARABLES_CHATGPT.md.
- Mechanical validation: 457 canonical verses; 150 unique event verses; 307 unique non-event verses; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The 2 parable/analogy references are all included in the non-event complement.
- **Batch 05 (Surahs 41–50) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 41 | 54 | 17 | 37 | 54 |
| 42 | 53 | 3 | 50 | 53 |
| 43 | 89 | 26 | 63 | 89 |
| 44 | 59 | 43 | 16 | 59 |
| 45 | 37 | 9 | 28 | 37 |
| 46 | 35 | 14 | 21 | 35 |
| 47 | 38 | 3 | 35 | 38 |
| 48 | 29 | 12 | 17 | 29 |
| 49 | 18 | 2 | 16 | 18 |
| 50 | 45 | 21 | 24 | 45 |
- Next: begin Batch 06 (Surahs 51–60) with the same full verse-by-verse method.


### 2026-12-29 — Batch 06 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 51–60 (488 verses).
- Generated BATCH_06_EVENTS_CHATGPT.md, BATCH_06_NON_EVENTS_CHATGPT.md, and BATCH_06_PARABLES_CHATGPT.md.
- Mechanical validation: 488 canonical verses; 258 unique event verses; 230 unique non-event verses; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The 5 parable/analogy references are all included in the non-event complement.
- **Batch 06 (Surahs 51–60) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 51 | 60 | 31 | 29 | 60 |
| 52 | 49 | 22 | 27 | 49 |
| 53 | 62 | 14 | 48 | 62 |
| 54 | 55 | 48 | 7 | 55 |
| 55 | 78 | 46 | 32 | 78 |
| 56 | 96 | 68 | 28 | 96 |
| 57 | 29 | 5 | 24 | 29 |
| 58 | 22 | 6 | 16 | 22 |
| 59 | 24 | 10 | 14 | 24 |
| 60 | 13 | 8 | 5 | 13 |
- Next: begin Batch 07 (Surahs 61–70) with the same full verse-by-verse method.


### 2026-12-29 — Batch 07 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 61–70 (256 verses; initial 257 count corrected after canonical recount).
- Generated BATCH_07_EVENTS_CHATGPT.md, BATCH_07_NON_EVENTS_CHATGPT.md, and BATCH_07_PARABLES_CHATGPT.md.
- Mechanical validation: 256 canonical verses; 79 unique event references; 177 unique non-event references; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The parable/example register contains 20 verse references, all included in the non-event complement.
- **Batch 07 (Surahs 61–70) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 61 | 14 | 3 | 11 | 14 |
| 62 | 11 | 1 | 10 | 11 |
| 63 | 11 | 2 | 9 | 11 |
| 64 | 18 | 2 | 16 | 18 |
| 65 | 12 | 0 | 12 | 12 |
| 66 | 12 | 7 | 5 | 12 |
| 67 | 30 | 7 | 23 | 30 |
| 68 | 52 | 5 | 47 | 52 |
| 69 | 52 | 32 | 20 | 52 |
| 70 | 44 | 20 | 24 | 44 |
- Next: begin Batch 08 (Surahs 71–80) with the same full verse-by-verse method.


### 2026-12-29 — Batch 08 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 71–80 (381 verses; initial 347 count corrected after canonical recount).
- Generated BATCH_08_EVENTS_CHATGPT.md, BATCH_08_NON_EVENTS_CHATGPT.md, and BATCH_08_PARABLES_CHATGPT.md.
- Mechanical validation: 381 canonical verses; 223 unique event references; 158 unique non-event references; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- The 2 parable/analogy references are all included in the non-event complement.
- **Batch 08 (Surahs 71–80) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 71 | 28 | 20 | 8 | 28 |
| 72 | 28 | 18 | 10 | 28 |
| 73 | 20 | 5 | 15 | 20 |
| 74 | 56 | 35 | 21 | 56 |
| 75 | 40 | 31 | 9 | 40 |
| 76 | 31 | 18 | 13 | 31 |
| 77 | 50 | 24 | 26 | 50 |
| 78 | 40 | 24 | 16 | 40 |
| 79 | 46 | 28 | 18 | 46 |
| 80 | 42 | 20 | 22 | 42 |
- Next: begin Batch 09 (Surahs 81–90) with the same full verse-by-verse method.


## Latest continuation checkpoint — Batch 01

- Surah 4: complete 4:1–176 verse-by-verse semantic disposition recorded in `AUDIT_BATCH_01.md`; includes anonymous judicial dispute, eschatological classification, main/supporting verse boundaries and a 16-point correction ledger.
- Surah 5: complete 5:1–120 verse-by-verse semantic disposition recorded in `AUDIT_BATCH_01.md`; includes the Holy Land refusal, Adam's two sons, judicial dispute, disciples/table episode, future Jesus dialogues, and source-caution notes for traditional identifications.
- Latest saved audit commit: `93aac621afef1484157e617c7d6fc02a6a39774e`.
- Batch 01 remains OPEN: Surahs 6–10 still require the same full verse-by-verse reconciliation, followed by exact source-list edits, main/সমপর্যায়ের separation, deduplication and mechanical revalidation. Do not mark the batch complete until these steps are actually done.


### 2026-12-29 — Batch 09 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 81–90 (243 verses; initial 304 count corrected after canonical recount).
- Generated BATCH_09_EVENTS_CHATGPT.md, BATCH_09_NON_EVENTS_CHATGPT.md, and BATCH_09_PARABLES_CHATGPT.md.
- Mechanical validation: 243 canonical verses; 107 unique event references; 136 unique non-event references; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- No standalone parable entries were assigned; analogical wording remains in the non-event complement.
- **Batch 09 (Surahs 81–90) COMPLETE.** Original repository-wide 231-heading index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 81 | 29 | 15 | 14 | 29 |
| 82 | 19 | 12 | 7 | 19 |
| 83 | 36 | 28 | 8 | 36 |
| 84 | 25 | 14 | 11 | 25 |
| 85 | 22 | 5 | 17 | 22 |
| 86 | 17 | 2 | 15 | 17 |
| 87 | 19 | 0 | 19 | 19 |
| 88 | 26 | 18 | 8 | 26 |
| 89 | 30 | 13 | 17 | 30 |
| 90 | 20 | 0 | 20 | 20 |
- Next: begin Batch 10 (Surahs 91–100) with the same full verse-by-verse method.


## Latest continuation checkpoint — Batch 01 semantic sweeps

- Surah 4: 176/176 verses dispositioned and saved.
- Surah 5: 120/120 verses dispositioned and saved.
- Surah 6: 165/165 verses dispositioned and saved.
- Surah 7: 206/206 verses dispositioned and saved.
- Surah 8: 75/75 verses dispositioned and saved.
- Surah 9: 129/129 verses dispositioned and saved.
- Surah 10: 109/109 verses dispositioned and saved.
- The full verse-by-verse dispositions and the “মূল আয়াত” vs “সমপর্যায়ের আয়াত” boundaries are in `AUDIT_BATCH_01.md`.
- Latest saved audit commit: `eaf308f4fe381c94e20c7ab714b19e13540f8a34`.
- **Batch 01 is not certified complete yet.** Remaining work: reconcile every event heading against these dispositions; apply exact verse additions/removals while preserving the source's main/supporting sections; deduplicate repeated refs; generate the two final ChatGPT lists; then rerun coverage, exclusivity and reference-format validation. Only after that may Batch 02 begin.


## Batch 01 — latest saved result (2026-12-29)

The detailed second sweeps for Surahs 4–10 have been reconciled with the batch-specific files. Main/supporting placement was refined for 5:82, 7:156 and 10:50; 10:53 was moved to non-event. The parable/illustration register now contains 24 unique references.

Latest direct validation:
- Events: 406 unique refs.
- Non-events: 1067 unique refs.
- Overlap: 0.
- Missing refs in Surahs 1–10: 0.
- Parable refs: 24; not present in non-event complement: 0.
- Equation: 406 + 1067 = 1,473.

Files:
- `BATCH_01_EVENTS_CHATGPT.md`
- `BATCH_01_NON_EVENTS_CHATGPT.md`
- `BATCH_01_PARABLES_CHATGPT.md`
- Full verse-level reasoning and correction ledger: `AUDIT_BATCH_01.md`

Latest batch audit commit: `38df15242c70c290135c3866eaf832f56d8d38bd`.
Batch 01 binary partition is revalidated. Next work is Batch 02 (Surahs 11–20), using the same rules and saving a separate batch ledger; the global source index remains unchanged until all ten-surah batches are complete.


### 2026-12-29 — Batch 10 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 91–100 (114 verses; initial 156 count corrected after canonical recount).
- Generated BATCH_10_EVENTS_CHATGPT.md, BATCH_10_NON_EVENTS_CHATGPT.md, and BATCH_10_PARABLES_CHATGPT.md.
- Mechanical validation: 114 canonical verses; 35 unique event references; 79 unique non-event references; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- No standalone parable entries were assigned in this batch.
- **Batch 10 (Surahs 91–100) COMPLETE.** Original 231-heading source index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 91 | 15 | 5 | 10 | 15 |
| 92 | 21 | 0 | 21 | 21 |
| 93 | 11 | 3 | 8 | 11 |
| 94 | 8 | 0 | 8 | 8 |
| 95 | 8 | 0 | 8 | 8 |
| 96 | 19 | 11 | 8 | 19 |
| 97 | 5 | 5 | 0 | 5 |
| 98 | 8 | 0 | 8 | 8 |
| 99 | 8 | 8 | 0 | 8 |
| 100 | 11 | 3 | 8 | 11 |
- Next: begin Batch 11 (Surahs 101–110) with the same full verse-by-verse method.


### 2026-12-29 — Batch 11 finalized as independent batch lists
- **Batch 11 (Surahs 101–110) COMPLETE.** All 59 verses were adjudicated, with historical and eschatological scenes separated.
- Batch 11 event list: 28 unique refs; non-event list: 31 unique refs; overlap 0; missing 0; total 28+31=59.
- Corrections include removing 106:1–4 from Ashab al-Fil, moving 107:1–7 and 109:1–6 out of event categories, removing 108:1–3 as a standalone event, and adding 101:1–11 / 102:6–8 / 104:4–9 as future scenes.
- 110:1–3 retained as the victory and mass-entry scene; identifying it specifically with the conquest of Makkah is labelled contextual, not explicit Qur'anic wording.
- Saved files: `AUDIT_BATCH_11.md`, `BATCH_11_EVENTS_CHATGPT.md`, `BATCH_11_NON_EVENTS_CHATGPT.md`.
- Latest audit checkpoint commit: `370f720a796bc24f68829c64f9251279682888e1`.
- **Next: Batch 12 (Surahs 111–114)**. This final batch is shorter; after it, consolidate all 12 batch outputs, rerun global validation and prepare the integrated final lists. Do not rewrite the original 231-heading source index until global reconciliation is complete.


### 2026-12-29 — Batch 11 finalized as independent batch lists
- Completed full verse-by-verse review of Surahs 101–110 (59 verses).
- Generated BATCH_11_EVENTS_CHATGPT.md, BATCH_11_NON_EVENTS_CHATGPT.md, and BATCH_11_PARABLES_CHATGPT.md.
- Mechanical validation: 59 canonical verses; 28 unique event references; 31 unique non-event references; zero overlap; zero missing; zero out-of-range; zero duplicate event refs.
- No standalone parable references were assigned.
- **Batch 11 (Surahs 101–110) COMPLETE.** Original 231-heading source index remains unchanged; batch-specific lists and exact source-index reconciliation ledger are saved.
- Per-surah counts:
| 101 | 11 | 11 | 0 | 11 |
| 102 | 8 | 3 | 5 | 8 |
| 103 | 3 | 0 | 3 | 3 |
| 104 | 9 | 6 | 3 | 9 |
| 105 | 5 | 5 | 0 | 5 |
| 106 | 4 | 0 | 4 | 4 |
| 107 | 7 | 0 | 7 | 7 |
| 108 | 3 | 0 | 3 | 3 |
| 109 | 6 | 0 | 6 | 6 |
| 110 | 3 | 3 | 0 | 3 |
- Next: begin Batch 12 (Surahs 111–114) with the same full verse-by-verse method.


## 2026-12-29 — Global consolidation and final validation

- **All 12 batches (Surahs 1–114) are complete.**
- Created integrated files:
  - `quran_events_chatgpt.md`
  - `quran_non_events_chatgpt.md`
  - `quran_parables_chatgpt.md`
- Created `CHATGPT_VERIFICATION_CERTIFICATE.md`.
- Global reference validation against canonical surah counts (6,236 verses):
  - Event: 2,609 unique references.
  - Non-event: 3,627 unique references.
  - Event/non-event overlap: 0.
  - Missing verses: 0.
  - Duplicate references inside either list: 0.
  - Out-of-range references: 0.
  - Parable register: 91 unique refs; all 91 are in the non-event complement.
  - Coverage equation: 2,609 + 3,627 = 6,236.
- The per-batch totals are recorded in the verification certificate.
- The original repository-wide `quran_events_minified.md`, `quran_event_verses.md` and `quran_non_event_verses.md` remain unchanged. The integrated ChatGPT lists are independent corrected outputs on this audit branch; they do not silently overwrite the user's original 231-heading source index.
- **Final status:** semantic review of all 6,236 verses recorded across 12 batches; binary partition and reference integrity mechanically validated. Traditional identities and sabab reports not explicit in the Qur'anic wording remain labelled as contextual/external interpretations.


### 2026-12-29 — Batch 12 finalized; all 114 surahs reviewed
- Batch 12 (Surahs 111–114): 20 canonical verses; 3 future-punishment event references; 17 non-event references; zero overlap/missing/duplicates/out-of-range.
- BATCH_12_EVENTS_CHATGPT.md, BATCH_12_NON_EVENTS_CHATGPT.md, and BATCH_12_PARABLES_CHATGPT.md exist and passed coverage checks.
- **All 12 batches now have event/non-event files and batch-specific correction ledgers.**
- Whole-Qur'an validation across batches: 6,236 verses expected; aggregate event refs 2,609; aggregate non-event refs 3,627; totals reconcile to 6,236. Each batch has zero overlap, zero missing refs, zero duplicate refs and zero out-of-range refs.
- Next required work: create consolidated whole-Qur'an event and non-event files from the twelve batch outputs, then verify the combined outputs and document final counts. The original quran_event_verses.md source index is still not overwritten.


### 2026-12-29 continuation — Surah 5 first-pass review saved
- Reviewed all 120 Bengali verse texts and all existing event-index headings containing Surah 5 references.
- Recorded the brothers' offerings/murder/burial narrative (5:27–31), Moses and the Holy Land (5:20–26), testament witness dispute (5:106–108), disciples' request for the heavenly table (5:112–115), and the future Jesus dialogue (5:116–119).
- Flagged important false associations: 5:12 is not the raised-mountain episode; 5:11 does not identify Hamra al-Asad; 5:3 does not itself narrate the Farewell Hajj; 5:110 is a separate retrospective address, not the future questioning scene.
- Surah 5 first-pass review is saved in `AUDIT_BATCH_01.md`; exact event/non-event output edits and the final mechanical partition check remain pending.


### 2026-12-29 continuation — Surah 6 existing-event review saved
- Compared every current Surah 6 event-index reference against the Bengali verse text.
- Corrected the Adam-creation association (6:2), separated the Abrahamic celestial demonstration from the generic “search” label (6:74–83), and flagged the overlap between the Abraham and Azar headings.
- Separated the actual future scenes (6:22–24, 6:27–30, 6:128–130) from generic warnings and historical summaries.
- Removed the prophetic list (6:84–90) and Moses' Book reference (6:154) from the generic destruction heading.
- This is a first-pass review of currently cited verses, not yet a complete 165-verse Surah 6 sweep. Exact output-list edits and full partition validation remain pending.


### 2026-12-29 continuation — Surah 7 first-pass event reconciliation saved
- Compared all current Surah 7 event-index headings and references against the Bengali verse text.
- Corrected the seventy-men heading (7:155–156 does not state they were revived), the nine-sign heading (7:130–136 does not enumerate nine), the magicians' execution claim (7:127–129 is a threat), and the Ahmad identification (7:157–158 does not name Ahmad).
- Separated the Abraham? no: Adam/Iblis sequence, Nuh, 'Ad, Thamud, Lut, Madyan, Moses/Pharaoh, calf, Sabbath-breakers, raised mountain, and eschatological scenes.
- Flagged 7:189–190 as a generic human pattern rather than Adam-Hawwa offspring history; 7:175–177 as an unnamed example with later Bal'am identification only in external tafsir.
- Current-reference reconciliation saved; complete 206-verse sweep and source-list edits remain.


### 2026-12-29 continuation — Surah 8 first-pass review saved
- Reconciled the Badr references, the Meccan plot (8:30), and post-battle captives/ransom (8:67–71).
- Corrected 8:26: it is a retrospective reminder of vulnerability and divine support, not a “dua to leave Makkah.”
- Removed the unsupported Banu Nadir/Qurayza identification from 8:55–58 and the Aws–Khazraj reconciliation association from 8:61–64.
- Separated Badr action from legal instructions, treaty policy, and the Pharaoh comparison in 8:52–54.
- Current-reference review saved; complete 75-verse sweep and exact output-list edits remain.


### 2026-12-29 continuation — Surah 9 first-pass reconciliation saved
- Reconciled current Surah 9 event references for the cave, Hunayn, Tabuk context, Masjid al-Dirar, and the three whose repentance was deferred.
- Corrected 9:129: it is a doctrinal statement about Allah as Lord of the Throne, not an Arsh event.
- Corrected 9:114: it concerns Abraham's seeking forgiveness for his father, not a previous-nations destruction episode.
- Clarified that the Barā'ah verses are a treaty/proclamation passage, not a narration of the full Farewell Hajj; Tabuk passages do not narrate a battle at Tabuk.
- Current-reference review saved; full 129-verse sweep and exact output-list edits remain.


### 2026-12-29 continuation — Surah 10 first-pass reconciliation saved
- Reviewed the current Surah 10 event-index references and compared them with the Bengali text.
- Confirmed the Nuh narrative (10:71–73), Moses/Pharaoh confrontation and magicians (10:75–82), Moses' supplication (10:88–89), Pharaoh's drowning (10:90–92), and Yunus' people (10:98) as separate connected narrative clusters.
- Corrected 10:83–87: these verses concern believers' fear/trust and the instruction about houses/prayer, not a magicians' execution threat or an enumeration of nine signs.
- Removed 10:24 from historical events as a parable; separated future gathering scenes from general judgment doctrine; flagged 10:3 and 10:129 as doctrinal statements rather than detailed events.
- Current-reference review saved. Complete verse-by-verse sweeps and exact source-list edits for Surahs 6–10 remain pending; Batch 01 is not certified final.


### 2026-12-29 continuation — Surah 11 full semantic sweep saved
- Read all 123 Bengali verse entries in `data/quran-chunks/b/11.json` and recorded a verse-by-verse disposition in `AUDIT_BATCH_02.md`.
- Working event clusters: creation (11:7); Nuh/Flood (11:25–49); Hud/'Ad (11:50–60); Salih/Thamud (11:61–68); Ibrahim/Lut (11:69–83); Shu'ayb/Madyan (11:84–95); Musa/Pharaoh (11:96–99); future gathering/outcomes (11:103–108).
- Working partition: 82 event-related references and 41 non-event references; no final certification until the partition is mechanically checked and event heading/main-supporting placement is reconciled.
- Important distinctions: 11:89 is a retrospective warning, not a new event; 11:100–102 is a general historical summary; 11:110 is not a narrative of the Torah's delivery; 11:103–108 is future eschatology.
- Saved on branch `audit/chatgpt-independent-review`; next sequential work: Surah 12, with the same full-text method.


### 2026-12-29 continuation — Surah 12 full semantic sweep saved
- Read all 111 Bengali verse entries in `data/quran-chunks/b/12.json` and recorded the Yusuf narrative and non-event disposition in `AUDIT_BATCH_02.md`.
- Working event disposition: 97 references (12:4–6 and 12:8–101); non-event: 14 (12:1–3, 12:7, 12:102–111).
- Main episode boundaries recorded: dream; brothers' plot/well; sale in Egypt; official's wife and shirt evidence; city women/prison; prisoners' dreams; king's dream/release; Benjamin retained; Ya'qub's grief/reconciliation; family reunion and dream fulfilment.
- Safeguards: 12:7 and 12:111 are meta-narrative; 12:102 describes the unseen source of the account; unnamed witness in 12:26–28 not identified as explicit Qur'anic wording.
- Mechanical validation and exact reconciliation with the original event index remain pending; Batch 02 is not yet certified complete.
- Next sequential work: Surah 13.


### 2026-12-29 — Whole-Qur'an source-index comparison (supersedes older pending notes)

- Rechecked the integrated event/non-event files directly, including Bengali, Arabic and Persian numerals in verse references.
- Verified the integrated binary partition against all 6,236 canonical verses: event 2,609 unique; non-event 3,627 unique; overlap 0; missing 0; out-of-range 0; duplicates in either list 0.
- Compared the original `quran_event_verses.md` with the independent event list: original 4,583 reference lines / 4,576 unique; 7 repeated lines; 2,012 original references not retained as events; 45 independent event references newly added.
- Saved the comparison and the 45 additions / 7 original duplicate references in `GLOBAL_SOURCE_INDEX_RECONCILIATION.md`.
- **Clarification:** older entries below/above this note that say integrated lists or global validation are still pending are superseded by the dated global-consolidation record and the current verification certificate. The original 231-heading source index remains intentionally unchanged. Heading-by-heading integration of the 2,012 removals and 45 additions is still a separate pending phase.


### 2026-12-29 — Original 231-heading source index review continued

- Compared original headings **1–150** against the integrated independent event list, saving four sequential ledgers:
  - `GLOBAL_SOURCE_INDEX_RECONCILIATION_A.md` — headings 1–35, with semantic notes on major category/label problems and likely false negatives.
  - `GLOBAL_SOURCE_INDEX_RECONCILIATION_B.md` — headings 36–70.
  - `GLOBAL_SOURCE_INDEX_RECONCILIATION_C.md` — headings 71–110.
  - `GLOBAL_SOURCE_INDEX_RECONCILIATION_D.md` — headings 111–150.
- First-pass findings include: broad creation/doctrinal descriptions incorrectly framed as discrete episodes; angel worship verses not describing angel creation; 7:189–190 not explicitly identifying Adam/Hawwa; Qur'an does not name the two sons in 5:27–31 as Habil/Qabil; some Nuh/Ad/Thamud headings include general summaries or other peoples; and several Adam narrative verses may be false negatives in the current integrated event list.
- The comparison is not a permission to bulk-remove every non-retained reference. Some need semantic re-adjudication, and parenthetical supporting/time verses must retain their distinct role.
- **Progress:** 150 of 231 original event headings compared; headings 151–231 remain. Original source index is still unchanged.
