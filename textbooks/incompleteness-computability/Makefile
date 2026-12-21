# অসম্পূর্ণতা ও গণনাযোগ্যতা
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: ic-screen-bn.pdf ic-print-bn.pdf ic-print-cover-bn.pdf index.html

print: ic-print-bn.pdf ic-print-cover-bn.pdf

# the cover reads the number of pages of the print version
ic-print-cover-bn.pdf: ic-print-bn.pdf

%-bn.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html ic-screen-bn.pdf
	convert ic-screen-bn.pdf[0] ic.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c ic-screen.tex ic-print.tex ic-print-cover.tex
