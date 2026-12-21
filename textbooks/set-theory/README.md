# সেটতত্ত্ব: একটি উন্মুক্ত ভূমিকা

_সেটতত্ত্ব: একটি উন্মুক্ত ভূমিকা_ হলো টিম বাটনের পাঠ্যবই
_[Set Theory: An Open Introduction](https://st.openlogicproject.org/)_-এর বাংলা অনুবাদ, যা সেটতত্ত্বের দর্শনের একটি
সংক্ষিপ্ত ভূমিকা। এটি সেই শিক্ষার্থীদের জন্য লেখা, যাদের যুক্তিবিদ্যায় সামান্য পটভূমি আছে, আর জানা আছে কিছুটা উচ্চ
বিদ্যালয়ের গণিত। বইটির পাঠ্যের অধিকাংশ এসেছে [টিম বাটনের](http://www.nottub.com/) _Open Set Theory_ থেকে।

এই বইয়ের শেষে পৌঁছে শিক্ষার্থীদের হয়তো কিছুটা ধারণা হবে:

- সেটতত্ত্ব কেন গড়ে উঠল;
- গণিতের বড় বড় অংশকে কীভাবে সেটতত্ত্ব + পাটিগণিতে নামিয়ে আনা যায়;
- পাটিগণিতকে কীভাবে সেটতত্ত্বের মধ্যে নিবেশিত করা যায়;
- সেটের সঞ্চয়ী-পর্যায়ক্রমিক ধারণার অর্থ কী দাঁড়ায়;
- ZFC-র স্বতঃসিদ্ধগুলিকে কীভাবে ন্যায্য প্রতিপন্ন করার চেষ্টা করা যেতে পারে।

এই অনুবাদ কৃত্রিম বুদ্ধিমত্তার করা; কোনো মানুষ এটি পর্যালোচনা করেননি। এই বইয়ের নিজস্ব পাঠ
(প্রারম্ভিক অধ্যায় “এই বইটি সম্পর্কে”, ভাগগুলির ভূমিকা, এবং ভাগ ও অধ্যায়ের শিরোনাম) অনুবাদ করেছে
Claude Opus 5.6 (Anthropic), max প্রয়াস স্তরে। অধ্যায়গুলি নেওয়া হয়েছে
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
- `locale/bn/textbooks/set-theory/`-এ
  `latexmk -r ../../latexmkrc settheory-screen.tex`, অথবা শুধু `make` চালান।

git দিয়ে:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN.git bn
cd bn/textbooks/set-theory
latexmk -r ../../latexmkrc settheory-screen.tex
```

`settheory-screen.tex` পর্দায় পড়ার জন্য রঙিন সংস্করণটি (`settheory-screen-bn.pdf`) তৈরি করে। এটি
`settheory.tex` লোড করে, যাতে আছে মূল বইটি; সেটি আবার `locale/bn/content/` থেকে অনূদিত পাঠ অন্তর্ভুক্ত করে।

[![ক্রিয়েটিভ কমন্স লাইসেন্স](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.bn)

[টিম বাটনের](http://nottub.com/)
_[Set Theory](https://st.openlogicproject.org/)_ বইটি
[ক্রিয়েটিভ কমন্স অ্যাট্রিবিউশন ৪.০ আন্তর্জাতিক লাইসেন্সের](https://creativecommons.org/licenses/by/4.0/deed.bn)
অধীনে প্রকাশিত; এই অনুবাদও একই লাইসেন্সের অধীন।

---
title: 'সেটতত্ত্ব: একটি উন্মুক্ত ভূমিকা'
lang: bn-Beng-IN
author:
- Tim Button
- Open Logic Project
description: |
  সেটতত্ত্ব ও তার দর্শনের উন্মুক্ত পাঠ্যবই Set Theory-র কৃত্রিম বুদ্ধিমত্তার করা বাংলা অনুবাদ
---
