# অসম্পূর্ণতা ও গণনাযোগ্যতা

_অসম্পূর্ণতা ও গণনাযোগ্যতা_ হলো রিচার্ড জাখের পাঠ্যবই
_[Incompleteness and Computability](https://ic.openlogicproject.org/)_-এর বাংলা অনুবাদ। গ্যোডেলের অসম্পূর্ণতা
উপপাদ্যসমূহ ও গণনাযোগ্যতা তত্ত্বের এই পাঠ্যবইটি ক্যালগেরি বিশ্ববিদ্যালয়ের যুক্তিবিদ্যা 3 (Logic III) পাঠক্রমের জন্য
ওপেন লজিক প্রকল্পের (Open Logic Project) উপর ভিত্তি করে তৈরি। এতে আছে পুনরাবৃত্ত অপেক্ষক তত্ত্ব, সংকেতবিন্যাসের
পাটিগণিতায়ন, প্রথম ও দ্বিতীয় অসম্পূর্ণতা উপপাদ্য, পাটিগণিতের মডেল, দ্বিতীয়-ক্রমের যুক্তিবিদ্যা এবং ল্যাম্বডা ক্যালকুলাস।

এই অনুবাদ কৃত্রিম বুদ্ধিমত্তার করা; কোনো মানুষ এটি পর্যালোচনা করেননি। এই বইয়ের নিজস্ব পাঠ
(মুখবন্ধ, অধ্যায়ের সারাংশ, এবং বইটির নিজের বিভাগ ও অধ্যায়) অনুবাদ করেছে Claude Opus 5.6 (Anthropic), max প্রয়াস স্তরে,
Gemini 4 Neon (Google)-এর অতিরিক্ত উচ্চ প্রয়াস স্তরে (extra high effort) করা একটি খসড়া থেকে। অধ্যায়গুলি নেওয়া হয়েছে
[ওপেন লজিক প্রকল্পের বাংলা অনুবাদ](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN)
(KokunoYumeto সংগ্রহ) থেকে; যে মডেলগুলি সেগুলি অনুবাদ করেছে, তাদের নাম সেই অনুবাদের README-তে আছে।

এই ডিরেক্টরিতে আছে কেবল এই বইয়ের নিজস্ব LaTeX ফাইলগুলি। বাকি বিষয়বস্তু আছে
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_-এ এবং তার
[বাংলা অনুবাদে](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN)।

সংকলন করতে:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) থেকে _Open Logic Text_ ডাউনলোড করুন, এবং তার
  `assets/photos` ফোল্ডারে [আলোকচিত্রগুলি](https://github.com/OpenLogicProject/photos) ও `assets/portraits`
  ফোল্ডারে [রেখাচিত্রের প্রতিকৃতিগুলি](https://github.com/OpenLogicProject/portraits) রাখুন।
- বাংলা অনুবাদটি সেই কপির `locale/bn` হিসেবে ক্লোন করুন।
- `locale/bn/textbooks/incompleteness-computability/`-এ
  `latexmk -r ../../latexmkrc ic-screen.tex`, অথবা শুধু `make` চালান।

git দিয়ে:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN.git bn
cd bn/textbooks/incompleteness-computability
latexmk -r ../../latexmkrc ic-screen.tex
```

`ic-screen.tex` পর্দায় পড়ার জন্য রঙিন সংস্করণটি (`ic-screen-bn.pdf`) তৈরি করে, আর
`ic-print.tex` তৈরি করে ছাপার জন্য সাদা-কালো সংস্করণটি (`ic-print-bn.pdf`, প্রচ্ছদ ছাড়া)। দুটিই
`ic.tex` লোড করে, যাতে আছে মূল বইটি; সেটি আবার `locale/bn/content/` থেকে অনূদিত পাঠ অন্তর্ভুক্ত করে।

[![ক্রিয়েটিভ কমন্স লাইসেন্স](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.bn)

[রিচার্ড জাখের](https://richardzach.org/)
_[Incompleteness and Computability](https://ic.openlogicproject.org/)_ বইটি
[ক্রিয়েটিভ কমন্স অ্যাট্রিবিউশন 4.0 আন্তর্জাতিক লাইসেন্সের](https://creativecommons.org/licenses/by/4.0/deed.bn)
অধীনে প্রকাশিত; এই অনুবাদও একই লাইসেন্সের অধীন।

---
title: 'অসম্পূর্ণতা ও গণনাযোগ্যতা: গ্যোডেলের অসম্পূর্ণতা উপপাদ্যসমূহের একটি উন্মুক্ত ভূমিকা'
lang: bn-Beng-IN
author:
- Richard Zach
- Open Logic Project
description: |
  পুনরাবৃত্ত অপেক্ষক তত্ত্ব, গ্যোডেলের অসম্পূর্ণতা উপপাদ্য, পাটিগণিতের মডেল, দ্বিতীয়-ক্রমের যুক্তিবিদ্যা ও ল্যাম্বডা ক্যালকুলাসের উন্মুক্ত পাঠ্যবই Incompleteness and Computability-র কৃত্রিম বুদ্ধিমত্তার করা বাংলা অনুবাদ
---
