# যদি এমন হতো?
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: wi-screen-bn.pdf wi-print-bn.pdf wi-print-cover-bn.pdf index.html

print: wi-print-bn.pdf wi-print-cover-bn.pdf

# the cover reads the number of pages of the print version
wi-print-cover-bn.pdf: wi-print-bn.pdf

%-bn.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html wi-screen-bn.pdf
	convert wi-screen-bn.pdf[0] wi.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c wi-screen.tex wi-print.tex wi-print-cover.tex
