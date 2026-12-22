# বক্স ও ডায়মন্ড

_বক্স ও ডায়মন্ড_ হলো রিচার্ড জাখের পাঠ্যবই
_[Boxes and Diamonds](https://bd.openlogicproject.org/)_-এর বাংলা অনুবাদ। মোডাল ও অন্যান্য অভিপ্রায়গত
যুক্তিবিদ্যার এই পাঠ্যবইটি ওপেন লজিক প্রকল্পের (Open Logic Project) উপর ভিত্তি করে তৈরি। এতে আছে স্বাভাবিক
মোডাল যুক্তিবিদ্যা, সম্পর্কমূলক অর্থতত্ত্ব, স্বতঃসিদ্ধমূলক ও ট্যাবলো প্রমাণপদ্ধতি, স্বজ্ঞাবাদী যুক্তিবিদ্যা এবং
প্রতিবাস্তব শর্তবচন।

এই অনুবাদ কৃত্রিম বুদ্ধিমত্তার করা; কোনো মানুষ এটি পর্যালোচনা করেননি। এই বইয়ের নিজস্ব পাঠ
(মুখবন্ধ, ভূমিকা, এবং ভাগ ও অধ্যায়ের শিরোনাম) অনুবাদ করেছে Claude Opus 5.6 (Anthropic), max প্রয়াস স্তরে। অধ্যায়গুলি নেওয়া হয়েছে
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
- `locale/bn/textbooks/boxes-and-diamonds/`-এ
  `latexmk -r ../../latexmkrc bd-screen.tex`, অথবা শুধু `make` চালান।

git দিয়ে:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN.git bn
cd bn/textbooks/boxes-and-diamonds
latexmk -r ../../latexmkrc bd-screen.tex
```

`bd-screen.tex` পর্দায় পড়ার জন্য রঙিন সংস্করণটি (`bd-screen-bn.pdf`) তৈরি করে, আর
`bd-print.tex` তৈরি করে ছাপার জন্য সাদা-কালো সংস্করণটি (`bd-print-bn.pdf`, প্রচ্ছদ ছাড়া)। দুটিই
`bd.tex` লোড করে, যাতে আছে মূল বইটি; সেটি আবার `locale/bn/content/` থেকে অনূদিত পাঠ অন্তর্ভুক্ত করে।

[![ক্রিয়েটিভ কমন্স লাইসেন্স](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.bn)

[রিচার্ড জাখের](https://richardzach.org/)
_[Boxes and Diamonds](https://bd.openlogicproject.org/)_ বইটি
[ক্রিয়েটিভ কমন্স অ্যাট্রিবিউশন 4.0 আন্তর্জাতিক লাইসেন্সের](https://creativecommons.org/licenses/by/4.0/deed.bn)
অধীনে প্রকাশিত; এই অনুবাদও একই লাইসেন্সের অধীন।

---
title: 'বক্স ও ডায়মন্ড: মোডাল যুক্তিবিদ্যার একটি উন্মুক্ত ভূমিকা'
lang: bn-Beng-IN
author:
- Richard Zach
- Open Logic Project
description: |
  মোডাল ও অন্যান্য অভিপ্রায়গত যুক্তিবিদ্যার উন্মুক্ত পাঠ্যবই Boxes and Diamonds-এর কৃত্রিম বুদ্ধিমত্তার করা বাংলা অনুবাদ
---
