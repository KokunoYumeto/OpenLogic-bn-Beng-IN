# content/first-order-logic/sequent-calculus/provability-propositional.tex

Alternative readings kept outside the translation. A suggested change here is not a statement by the original authors.

English version 6a18673f6b91851f9e3b41088736cd8e44c5c215. Earlier translation SHA-256 9306724d696dfa915bf0e446cef4c76e736fed10a38c243f6f1fb4a1755a0e5c.

## Earlier suggestion for fol/seq/ppr · line 50

~~~tex
\Axiom$!A \fCenter !A$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !A$
      \Axiom$!B \fCenter !B$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !B$
      \RightLabel{\RightR{\land}}
~~~
