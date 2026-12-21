# মধ্যম স্তরের যুক্তিবিদ্যা
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: il-screen-bn.pdf il-print-bn.pdf il-print-cover-bn.pdf index.html

print: il-print-bn.pdf il-print-cover-bn.pdf

# the cover reads the number of pages of the print version
il-print-cover-bn.pdf: il-print-bn.pdf

%-bn.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html il-screen-bn.pdf
	convert il-screen-bn.pdf[0] il.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c il-screen.tex il-print.tex il-print-cover.tex
