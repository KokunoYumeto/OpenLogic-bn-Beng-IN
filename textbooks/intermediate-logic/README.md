# মধ্যম স্তরের যুক্তিবিদ্যা

_মধ্যম স্তরের যুক্তিবিদ্যা_ হলো মাইকেল হ্যালেট ও রিচার্ড জাখের পাঠ্যবই
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_-এর বাংলা অনুবাদ।
মৌলিক সেটতত্ত্ব, প্রথম-ক্রমের যুক্তিবিদ্যা ও গ্যোডেলের অসম্পূর্ণতা উপপাদ্যসমূহের এই পাঠ্যবইটি ম্যাকগিল বিশ্ববিদ্যালয়ের
Intermediate Logic পাঠক্রমের জন্য ওপেন লজিক প্রকল্পের (Open Logic Project) উপর ভিত্তি করে তৈরি।

এই অনুবাদ কৃত্রিম বুদ্ধিমত্তার করা; কোনো মানুষ এটি পর্যালোচনা করেননি। এই বইয়ের নিজস্ব পাঠ
(প্রারম্ভিক অধ্যায় “এই বই সম্পর্কে”, সারাংশ 15 ও 18, তার্স্কি ও ল্যোবের উপপাদ্যের বিভাগ, এবং ভাগ ও অধ্যায়ের
শিরোনাম) অনুবাদ করেছে Claude Opus 5.6 (Anthropic), max প্রয়াস স্তরে; এর মধ্যে প্রারম্ভিক অধ্যায়, শিরোনাম
ও সারাংশ 15 অনূদিত হয়েছে Gemini 4 Neon (Google)-এর অতিরিক্ত উচ্চ প্রয়াস স্তরে (extra high effort) করা
একটি খসড়া থেকে।
অধ্যায়ের সারাংশ 1, 2, 3, 4, 6, 7, 8, 10, 11 ও 12 হলো _সেট, যুক্তি, গণনা_ (Sets, Logic, Computation)
বইটির সারাংশ, যেগুলি অনুবাদ করেছে GPT-6.1 Sol (OpenAI), ultra যুক্তিপ্রয়াস স্তরে (reasoning effort), আর পরে
সম্পাদনা করেছে GPT-6.3 Astra (OpenAI), max যুক্তিপ্রয়াস স্তরে; সারাংশ 14, 16, 17 ও 19 এবং পাটিগাণিতিক তত্ত্বে নিষ্পাদনের পরিশিষ্টটি নেওয়া হয়েছে _অসম্পূর্ণতা ও গণনাযোগ্যতা_
(Incompleteness and Computability) থেকে, যেগুলি অনুবাদ করেছে Claude Opus 5.6 (Anthropic), max প্রয়াস স্তরে,
Gemini 4 Neon (Google)-এর খসড়া থেকে। অধ্যায়গুলি নেওয়া হয়েছে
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
- `locale/bn/textbooks/intermediate-logic/`-এ
  `latexmk -r ../../latexmkrc il-screen.tex`, অথবা শুধু `make` চালান।

git দিয়ে:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN.git bn
cd bn/textbooks/intermediate-logic
latexmk -r ../../latexmkrc il-screen.tex
```

`il-screen.tex` পর্দায় পড়ার জন্য রঙিন সংস্করণটি (`il-screen-bn.pdf`) তৈরি করে, আর
`il-print.tex` তৈরি করে ছাপার জন্য সাদা-কালো সংস্করণটি (`il-print-bn.pdf`, প্রচ্ছদ ছাড়া)। দুটিই
`il.tex` লোড করে, যাতে আছে মূল বইটি; সেটি আবার `locale/bn/content/` থেকে অনূদিত পাঠ অন্তর্ভুক্ত করে।

[![ক্রিয়েটিভ কমন্স লাইসেন্স](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.bn)

[মাইকেল হ্যালেট](https://www.mcgill.ca/philosophy/michael-frank-hallett) ও
[রিচার্ড জাখের](https://richardzach.org/)
_[Intermediate Logic](https://builds.openlogicproject.org/textbooks/intermediate-logic/)_ বইটি
[ক্রিয়েটিভ কমন্স অ্যাট্রিবিউশন 4.0 আন্তর্জাতিক লাইসেন্সের](https://creativecommons.org/licenses/by/4.0/deed.bn)
অধীনে প্রকাশিত; এই অনুবাদও একই লাইসেন্সের অধীন।

---
title: 'মধ্যম স্তরের যুক্তিবিদ্যা: একটি উন্মুক্ত ভূমিকা'
lang: bn-Beng-IN
author:
- Michael Hallett
- Richard Zach
- Open Logic Project
description: |
  মৌলিক সেটতত্ত্ব, প্রথম-ক্রমের যুক্তিবিদ্যা ও গ্যোডেলের অসম্পূর্ণতা উপপাদ্যসমূহের উন্মুক্ত পাঠ্যবই Intermediate Logic-এর কৃত্রিম বুদ্ধিমত্তার করা বাংলা অনুবাদ
---
