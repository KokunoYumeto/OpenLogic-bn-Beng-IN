# সেট, যুক্তি, গণনা

[![সেট, যুক্তি, গণনা](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/latest/download/slc-bn.png)](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/latest/download/slc-screen-bn.pdf)

_সেট, যুক্তি, গণনা_ হলো অধিযুক্তিবিদ্যার প্রাথমিক পাঠ্যবই, Richard Zach-এর
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_-এর বাংলা
অনুবাদ। এতে আছে অনানুষ্ঠানিক সেটতত্ত্ব, প্রথম-ক্রমের যুক্তিবিদ্যা,
সিকোয়েন্ট কলন ও স্বাভাবিক নিষ্পাদন, পূর্ণতা, সংহতি ও
লোয়েনহাইম–স্কোলেম উপপাদ্য, টুরিং যন্ত্র, এবং থামার সমস্যা ও
প্রথম-ক্রমের যুক্তিবিদ্যার অনির্ণেয়তা। বইটি সেই স্নাতক স্তরের
শিক্ষার্থীদের জন্য, যাঁদের বিধিবদ্ধ যুক্তিবিদ্যার কিছু পূর্বজ্ঞান আছে,
যেমন _[forall x](https://forallx.openlogicproject.org)_-এ যা পড়ানো হয়।

- [পর্দায় পড়ার সংস্করণ (PDF)](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/latest/download/slc-screen-bn.pdf)
- [ছাপার সংস্করণ (PDF)](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/latest/download/slc-print-bn.pdf)
- [EPUB](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/latest/download/slc-bn.epub)
- [প্রচ্ছদ (PDF)](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/releases/latest/download/slc-print-cover-bn.pdf)

অনুবাদটি কৃত্রিম বুদ্ধিমত্তার করা, কোনো মানুষ এটি পর্যালোচনা করেননি। এই বইয়ের
মুখবন্ধ, অধ্যায়গুলির সারাংশ ও পরিভাষাকোষ অনুবাদ ও সম্পাদনা করেছে OpenAI Codex
(GPT-6.1 Sol, reasoning effort ultra); বহুবচনের বিভক্তির বানান সম্পাদনা করেছে
OpenAI Codex (GPT-6 Astra, reasoning effort ultra); ইংরেজি পাঠের `0c87d6b9`
সংস্করণ অনুযায়ী অনুবাদ, পরিভাষাকোষের সংযোগ ও সম্পাদনা করেছে OpenAI Codex
(GPT-6.3 Astra, reasoning effort max)। Claude Opus 5.6 (Anthropic), effort high,
এই পাঠগুলি বর্তমান ইংরেজি পাঠের সঙ্গে মিলিয়ে দেখেছে এবং মূল বইয়ের ফাইলগুলির
বিন্যাসে এনেছে। অধ্যায়গুলি নেওয়া হয়েছে
[Open Logic Project-এর বাংলা অনুবাদ](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/blob/main/README.md)
(KokunoYumeto সংগ্রহ) থেকে; যে মডেলগুলি সেগুলি অনুবাদ করেছে, তাদের নাম সেই
README-তে আছে।

এই ডিরেক্টরিতে আছে শুধু এই বইয়ের নিজস্ব LaTeX ফাইল ও অলংকরণ। বাকি বিষয়বস্তু আছে
_[Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/)_ ও তার বাংলা
অনুবাদে।

সংকলন করতে হলে:

- [GitHub](https://github.com/OpenLogicProject/OpenLogic/) থেকে _Open Logic Text_
  ডাউনলোড করুন; [আলোকচিত্রগুলি](https://github.com/OpenLogicProject/photos)
  থাকবে `assets/photos`-এ এবং
  [রেখাচিত্রের প্রতিকৃতিগুলি](https://github.com/OpenLogicProject/portraits)
  `assets/portraits`-এ।
- বাংলা অনুবাদটি সেই অনুলিপির `locale/bn` হিসেবে ক্লোন করুন।
- `locale/bn/textbooks/sets-logic-computation/`-এ
  `latexmk -r ../../latexmkrc slc-screen.tex`, অথবা শুধু `make` চালান।

git দিয়ে:
```
git clone https://github.com/OpenLogicProject/OpenLogic.git
cd OpenLogic/assets
git clone https://github.com/OpenLogicProject/portraits.git
git clone https://github.com/OpenLogicProject/photos.git
cd ../locale
git clone https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN.git bn
cd bn/textbooks/sets-logic-computation
latexmk -r ../../latexmkrc slc-screen.tex
```

`slc-screen.tex` থেকে পর্দায় পড়ার রঙিন সংস্করণটি (`slc-screen-bn.pdf`) তৈরি হয়,
আর `slc-print.tex` থেকে ছাপার সাদাকালো সংস্করণটি (`slc-print-bn.pdf`)। দুটিই
`slc.tex` ফাইলটি পড়ে, যাতে মূল বইটি আছে; সেটি আবার `locale/bn/content/` থেকে
অনূদিত পাঠ নেয়।

[![ক্রিয়েটিভ কমন্স লাইসেন্স](https://mirrors.creativecommons.org/presskit/buttons/88x31/png/by.png)](https://creativecommons.org/licenses/by/4.0/deed.bn)

[Richard Zach](https://richardzach.org/)-এর
_[Sets, Logic, Computation](https://slc.openlogicproject.org/)_
[ক্রিয়েটিভ কমন্স অ্যাট্রিবিউশন 4.0 আন্তর্জাতিক
লাইসেন্সের](https://creativecommons.org/licenses/by/4.0/deed.bn) অধীনে পাওয়া যায়;
অনুবাদটিও একই লাইসেন্সের অধীনে। প্রচ্ছদ ও অলংকরণের রেখাচিত্রগুলি ম্যাথিউ
লেডবিটারের আঁকা, CC BY-NC 4.0 লাইসেন্সের অধীনে; আলোকচিত্রগুলির নিজস্ব শর্ত আছে,
যা আলোকচিত্রের স্বীকৃতিতে দেওয়া আছে।

---
title: 'সেট, যুক্তি, গণনা: অধিযুক্তিবিদ্যার একটি উন্মুক্ত ভূমিকা'
lang: bn
author:
- Richard Zach
- Open Logic Project
description: |
  Richard Zach-এর অধিযুক্তিবিদ্যার উন্মুক্ত পাঠ্যবই Sets, Logic, Computation-এর কৃত্রিম বুদ্ধিমত্তার করা বাংলা অনুবাদ: প্রথম-ক্রমের যুক্তিবিদ্যার প্রমাণতত্ত্ব ও মডেল তত্ত্ব, পূর্ণতা উপপাদ্য, টুরিং যন্ত্রে গণনাযোগ্যতা, এবং প্রথম-ক্রমের যুক্তিবিদ্যার অনির্ণেয়তা
---
