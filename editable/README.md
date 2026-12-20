# সেট, যুক্তি, গণনা — HTML, EPUB ও PDF তৈরি

এই উৎস-প্যাকেজে বইটির সম্পাদনযোগ্য LaTeX ফাইল, চিত্র, ফন্ট, তথ্যসূত্র এবং HTML ও EPUB তৈরির প্রোগ্রাম আছে। বইয়ের শুরুতে মূল লেখক, অনুবাদ ও চিত্রের স্বীকৃতি এবং ব্যবহারের শর্ত দেওয়া আছে। ছবি ও ফন্টের নিজস্ব লাইসেন্সও উৎসের সঙ্গে আছে।

## HTML ও EPUB

ZIP ফাইলটি একটি খালি ফোল্ডারে খুলুন। সেখানে `rebuild_web.py` ফাইলটি পাবেন। বইটির এই সংস্করণ তৈরিতে Python 3.13, Pandoc 3.9.0.2, Poppler-এর `pdftocairo` এবং Java 21 ব্যবহার করা হয়েছে। EPUB যাচাই করতে EPUBCheck 5.3.0-এর সম্পূর্ণ প্যাকেজটি খুলে রাখুন। `epubcheck.jar` ও তার `lib` ফোল্ডারটি পাশাপাশি থাকা দরকার।

PowerShell-এ উৎসের মূল ফোল্ডার থেকে চালান

    python -m venv .venv
    ./.venv/Scripts/python -m pip install -r requirements.txt
    ./.venv/Scripts/python rebuild_web.py --epubcheck-jar ../epubcheck-5.3.0/epubcheck.jar --out ../readers

Linux বা macOS-এ একই নির্দেশগুলিতে `./.venv/Scripts/python`-এর জায়গায় `./.venv/bin/python` ব্যবহার করুন। EPUBCheck অন্য কোথাও রাখা থাকলে `--epubcheck-jar`-এর পরে তার পথটি লিখুন। ফলাফলের জন্য উৎসের বাইরে নতুন একটি ফোল্ডার বেছে নিন।

`readers/reader.html` ব্রাউজারে খুলতে পারেন। চিত্র ও ফন্টগুলি পড়ার জন্য তার পাশের `assets` ফোল্ডারটি রাখুন। সম্পূর্ণ HTML সংস্করণটি অন্য কোথাও নিয়ে যেতে `reader-html.zip` ব্যবহার করুন। ই-বুক রিডারে পড়ার ফাইলটি `reader.epub`। সমীকরণগুলি MathML-এ লেখা। চিত্রের পাশের দৃষ্টিগ্রাহ্য লিঙ্ক থেকে তার বিস্তারিত বাংলা বিবরণে যেতে পারবেন।

## PDF ও সম্পাদনযোগ্য LaTeX

XeLaTeX, xdvipdfmx, BibTeX, MakeIndex, makeglossaries, Perl ও TeX Gyre Pagella সহ একটি পূর্ণ TeX ব্যবস্থা প্রয়োজন। উৎসের মূল ফোল্ডারে নিচের নির্দেশটি চালান। ফলাফলের জন্য উৎসের বাইরে একটি নতুন ফোল্ডার বাছুন।

    python rebuild_pdf.py --out ../pdf-bn

পর্দায় পড়ার জন্য slc-screen-bn.pdf, ছাপার জন্য slc-print-bn.pdf এবং সেই মাপের মলাটের জন্য slc-print-cover-bn.pdf ব্যবহার করুন। ছাপার বইটির পৃষ্ঠাসংখ্যা থেকে মলাটের পিঠের প্রস্থ নির্ধারিত হয়। অধ্যায়ের পাঠ আছে `source/locale/bn/content` ফোল্ডারে। বই সাজানোর ফাইল ও সারাংশ আছে `source/locale/bn/textbooks/sets-logic-computation` ফোল্ডারে। পাঠ সম্পাদনা করলে সূত্রের উচ্চারণ, অনুচ্ছেদ ও চিত্রের নির্দেশ এবং পৃষ্ঠাসংখ্যা মিলিয়ে নিন। HTML ও EPUB তৈরির নির্দেশটি কেবল এই সংস্করণের জন্য প্রযোজ্য।

## রচনা ও অনুবাদ

মূল রচনা ওপেন লজিক প্রকল্পের লেখক ও অবদানকারীদের। ভারতীয় বাংলা পাঠ OpenAI Codex-এর এআই অনুবাদ। পূর্ববর্তী অনুবাদ ও পর্যালোচনায় GPT-5.6 Sol ও GPT-6 Sol ব্যবহৃত হয়েছে। প্রকাশিত সংশোধন ও পুনঃপর্যালোচনায় GPT-6.1 Sol ব্যবহৃত হয়েছে। নথিভুক্ত প্রচেষ্টা-স্তর Ultra। পূর্ববর্তী বাংলা সংস্করণের ফন্ট ও পৃষ্ঠাবিন্যাস এবং বানান সম্পাদনায় OpenAI Codex (GPT-6 Astra, Ultra)। এই পাঠ্যপুস্তকের পাঠসম্পাদনা, পরিভাষার সংযোগ, পৃষ্ঠাবিন্যাস ও নির্মাণপদ্ধতির রূপান্তরে OpenAI Codex (GPT-6.3 Astra)।

সূত্রের বাংলা পাঠ। পূর্ববর্তী সংস্করণের পাঠ ও প্রসঙ্গের মিল নির্ধারণ করেছে OpenAI Codex (GPT-6 Astra, Ultra)। এই সংস্করণের নতুন পাঠ, সম্পাদনা ও প্রসঙ্গের মিল নির্ধারণ করেছে OpenAI Codex (GPT-6.3 Astra)।

## Sources and permissions

*Sets, Logic, Computation* by [Richard Zach](https://github.com/rzach/sets-logic-computation/tree/6178f32f61645f3b62ef621b4c5a88f8e67778ad) draws on [The Open Logic Text](https://github.com/OpenLogicProject/OpenLogic/tree/a699128f273f258ed289b7219c29db3a037c4877) by the Open Logic Project authors and contributors named in the front matter. The [translation](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/tree/f42061a72adeeec71ef2164ea00aa5515cfc05e7) and [course materials](https://github.com/KokunoYumeto/OpenLogic-bn-Beng-IN/tree/7d3180a783538dce02c3657d0d1c7b2ca3031be9) are AI-translated. The text is offered under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The print and web editions share the same 176 source sections.

[Matthew Leadbeater’s portraits](https://github.com/OpenLogicProject/portraits/tree/1a92d54a0bf964d35b5300f45f1830749c462544) are © 2016 Matthew Leadbeater, [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Consult the photograph credits in the book and the individual notices under `source/assets/photos` for the [biographical photographs](https://github.com/OpenLogicProject/photos/tree/81c1990df896568410b452fea68b81cbb6ce46fa). Image, font, software and institutional mark terms apply separately. For teaching, use the illustrated book noncommercially and observe each image’s terms.

The HTML and EPUB include MathML, formula readings and diagram descriptions. These are AI-produced readings. They have not been tested with a live screen reader. The PDF build works on a copy of the sources. The web build uses the enclosed edition’s numbers, figures and formula readings. It checks the input files before use, so keep an unedited copy for that command.
