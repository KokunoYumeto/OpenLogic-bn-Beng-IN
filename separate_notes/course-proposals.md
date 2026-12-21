# Suggested readings outside Sets, Logic, Computation

These alternatives came from the earlier course edition. They are kept here for comparison with the authors’ text. Each reason records the rationale for the suggestion. No recommendation to adopt it is implied.

The translations follow KokunoYumeto/OpenLogic-bn-Beng-IN at f42061a72adeeec71ef2164ea00aa5515cfc05e7. The English reference is 6a18673f6b91851f9e3b41088736cd8e44c5c215.

## content/first-order-logic/beyond/higher-order-logic.tex

### Proposal near line 86

The argument in a term of type tau to sigma belongs to tau.

~~~tex
$\tau$
~~~

## content/first-order-logic/beyond/second-order-logic.tex

### Proposal near line 139

Use the same successor notation in all of the second-order arithmetic axioms.

~~~tex
x' = y'
~~~

## content/first-order-logic/completeness/construction-of-model.tex

### Proposal near line 249

The completeness argument here generalizes B(t).

~~~tex
$\lforall[x][!B(x)] \in
      \Gamma^*$
~~~

## content/first-order-logic/completeness/henkin-expansions.tex

### Proposal near line 138

Show the variable argument of the indexed formula before taking its universal closure.

~~~tex
$\lforall[x_n][\lnot !A_n(x_n)]$
~~~

## content/first-order-logic/natural-deduction/provability-consistency.tex

### Proposal

The discharge macro already supplies the classical rule name. One inference has one label and one discharge.

~~~tex
\DischargeRule{\FalseCl}{1}
~~~

## content/first-order-logic/natural-deduction/proving-things-quant.tex

### Proposal near line 37

The eigenvariable condition applies to the existential premise with a negated matrix.

~~~tex
$\lexists[x][\lnot !A(x)]$
~~~

## content/first-order-logic/natural-deduction/quantifier-rules.tex

### Proposal

The displayed forbidden derivation discharges assumption 1 at existential elimination. The marked universal introduction above it still violates the eigenvariable condition.

~~~tex
\DischargeRule{\Elim{\lexists}}{1}
  \BinaryInfC{$\lforall[x][!A(x)]$}
~~~

## content/first-order-logic/proof-systems/sequent-calculus.tex

### Proposal

Antecedent and succedent have independent lengths m and n, as in the rules and proofs section.

~~~tex
!A_m \Sequent !B_1, \dots, !B_n,
~~~

## content/first-order-logic/proof-systems/tableaux.tex

### Proposal

The two last formulas are the conjuncts of the true conjunction on line 2. The false-conjunction rule takes the connective as its name.

~~~tex
\TRule{\True}{\land}[2]
~~~

### Proposal

The two last formulas are the conjuncts of the true conjunction on line 2. The false-conjunction rule takes the connective as its name.

~~~tex
\TRule{\False}{\land}
~~~

## content/first-order-logic/sequent-calculus/provability-propositional.tex

### Proposal near line 50

The right conjunction rule requires a common antecedent. Explicitly weaken the two identity sequents as the earlier Bengali course did.

~~~tex
\Axiom$!A \fCenter !A$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !A$
      \Axiom$!B \fCenter !B$
      \doubleLine
      \UnaryInf$!A, !B \fCenter !B$
      \RightLabel{\RightR{\land}}
~~~

## content/first-order-logic/sequent-calculus/proving-things.tex

### Proposal near line 169

The disjunction in each of the two branches is not A or not B.

~~~tex
$!B, \lnot !A \lor \lnot !B \Sequent \quad$
~~~

### Proposal near line 168

The disjunction in each of the two branches is not A or not B.

~~~tex
$!A, \lnot !A \lor \lnot !B \Sequent \quad$
~~~

### Proposal

The exchange swaps two antecedents. Keep both of the genuine succedent exchanges as right exchanges.

~~~tex
\RightLabel{\LeftR{\Exchange}}
\UnaryInf$ !A, \lnot !A \lor !B \fCenter !B $
~~~

## content/first-order-logic/sequent-calculus/soundness.tex

### Proposal near line 222

Universal-left soundness uses substitution for a free x. When x does not occur free, the instance is the same sentence and the domain is nonempty.

~~~tex
(a)-তে $!A(x)$-এ $x$ মুক্ত থাকলে \olref[syn][sem]{prop:quant-terms} অনুসারে
~~~

### Proposal near line 223

Universal-left soundness uses substitution for a free x. When x does not occur free, the instance is the same sentence and the domain is nonempty.

~~~tex
$ হলে $\Sat{M}{!A(t)}$। আর $x$ মুক্ত না থাকলে $!A(t)$ ও $!A(x)$ একই বাক্য। আধার অশূন্য বলে এই ক্ষেত্রেও সার্বিক বাক্যটি সত্য হলে ওই দৃষ্টান্তটি সত্য। যেহেতু
~~~

## content/first-order-logic/syntax-and-semantics/assignments.tex

### Proposal near line 182

The two x-variants extend the corresponding two assignments separately.

~~~tex
$s_2' = \Subst{s_2}{m}{x}$
~~~

### Proposal near line 181

The two x-variants extend the corresponding two assignments separately.

~~~tex
$s_1' = \Subst{s_1}{m}{x}$
~~~

### Proposal near line 89

The first entry of the ordered k-tuple is the value of term 1.

~~~tex
$\langle \Value{t_1}{M}[s_2], \ldots, \Value{t_k}{M}[s_2] \rangle
    \in \Assign{R}{M}$
~~~

## content/first-order-logic/syntax-and-semantics/formation-sequences.tex

### Proposal near line 45

A k-place function needs k inputs indexed from 0 to k minus 1.

~~~tex
$t_i \ident f(t_{m_0},\dotsc,t_{m_{k-1}})$
~~~

### Proposal near line 44

A k-place function needs k inputs indexed from 0 to k minus 1.

~~~tex
$m_0,\dotsc,m_{k-1} < i$
~~~

### Proposal near line 193

Apply induction for the fixed language L of the proposition.

~~~tex
\Frm[L]
~~~

### Proposal near line 193

The formation argument requires syntactic identity.

~~~tex
!A \ident
(!A_j \land !A_k)
~~~

## content/first-order-logic/syntax-and-semantics/main-operator.tex

### Proposal near line 89

Keep the closing parenthesis inside the formula when it is converted to MathML.

~~~tex
$(!A \land !B)$
~~~

### Proposal near line 90

Keep the closing parenthesis inside the formula when it is converted to MathML.

~~~tex
$(!A \lor !B)$
~~~

### Proposal near line 91

Keep the closing parenthesis inside the formula when it is converted to MathML.

~~~tex
$(!A \lif !B)$
~~~

## content/methods/induction/induction-on-N.tex

### Proposal near line 33

The variable bound by the induction step is k.

~~~tex
$k$
~~~

### Proposal near line 62

Separate zero dice from the induction over positive numbers.

~~~tex
\par\smallskip\noindent শূন্য পাশার একমাত্র মোট শূন্য। তাই $P(0)$ আলাদাভাবে সত্য; $P(1)$-ভিত্তি ও $k\geq 1$-এ উত্তরসূরি-ধাপ ধনাত্মক সংখ্যাগুলির দাবি প্রমাণ করে। দুই অংশ মিলে সব স্বাভাবিক সংখ্যার দাবি পাওয়া যায়।
ধনাত্মক সংখ্যাগুলির জন্য আরোহ প্রয়োগ করতে প্রমাণ করি:
\begin{enumerate}
~~~

### Proposal near line 68

Separate zero dice from the induction over positive numbers.

~~~tex
প্রত্যেক $k\geq 1$-এর জন্য $P(k)$ হলে~$P(k+1)$
~~~

## content/methods/induction/strong-induction.tex

### Proposal near line 46

The vacuous premise at k equal to zero ranges over P(l) for l below zero.

~~~tex
$P(l)$
~~~

### Proposal near line 22

Explain when the vacuous case gives the base in strong induction.

~~~tex
\par\smallskip\noindent এখানে সংখ্যাগুলি স্বাভাবিক সংখ্যা। পূর্বসূরির ধাপ $P(k-1)$ থেকে $P(k)$ কেবল $k\geq 1$-এর জন্য। প্রবল আরোহে $k=0$ হলে সব $l<k$-এর উপর পূর্বধারণাটি শূন্যক্ষেত্রে সত্য; সকল $k$-এর শর্তাধীন ধাপে তাই $P(0)$-ও পাওয়া যায়। ধাপটি শুধু ধনাত্মক $k$-এর জন্য দেখালে শূন্যের ভিত্তিক্ষেত্রটি আলাদাভাবে প্রমাণ করতে হবে।

আরোহের নীতির একটি রূপভেদে
~~~

## content/methods/proofs/inference-patterns.tex

### Proposal near line 327

The set A is nonempty iff it has an element x.

~~~tex
$A \neq \emptyset$
~~~

## content/methods/proofs/proof-by-contradiction.tex

### Proposal near line 144

The negated inclusion has a witness outside the union of A and B.

~~~tex
$x \notin A \cup B$
~~~

### Proposal near line 92

Separate negation introduction from classical double-negation elimination.

~~~tex
\par\smallskip\noindent শাস্ত্রীয় যুক্তিতে $p$ ধরে বিরোধ থেকে $\lnot p$ পাওয়া নঞর্থকতা-প্রবর্তন। অন্যদিকে $\lnot p$ ধরে বিরোধ থেকে আগে $\lnot\lnot p$ পাওয়া যায়; সেখান থেকে $p$ পেতে দ্বিনঞর্থকতা-অপসারণ লাগে। স্বজ্ঞাবাদী যুক্তিতে এই শেষ ধাপটি সাধারণভাবে চলে না।

আগের উদাহরণে আমাদের লক্ষ্য ছিল
~~~

### Proposal

Name the witness of the failed inclusion explicitly in the display as well as in the two cases.

~~~tex
$x \notin B$
~~~

## content/sets-functions-relations/functions/function-basics.tex

### Proposal near line 57

The example names both the input of g and its successor using x.

~~~tex
$x$
~~~

## content/sets-functions-relations/size-of-sets/comparing-size.tex

### Proposal near line 55

Compare the diagonal set with the image of each x in the entire domain A.

~~~tex
$x \in
  A$
~~~

## content/sets-functions-relations/size-of-sets/enumerability.tex

### Proposal near line 89

The displayed f(7) equals minus the ceiling of 6 divided by 2.

~~~tex
0 & 1 & -1 & 2 & -2 & 3 & -3 & \dots
~~~

## content/sets-functions-relations/size-of-sets/equinumerous-sets.tex

### Proposal near line 57

The function f sends x in A to y in B. The enumeration g has domain the positive integers.

~~~tex
$f(x) = y$
~~~

### Proposal near line 49

The function f sends x in A to y in B. The enumeration g has domain the positive integers.

~~~tex
$f(x) = y$
~~~

## content/sets-functions-relations/size-of-sets/reduction.tex

### Proposal near line 51

After n zeroes the image must have an infinite tail, here of ones, to be in the given codomain.

~~~tex
\[
h(n) = \underbrace{000\dots0}_{\text{$n$টি $0$}}111\dots
\]
~~~

## content/turing-machines/machines-computations/combining-machines.tex

### Proposal near line 68

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact. The first case must exclude undefined transitions for which the third case starts the second machine.

~~~tex
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

### Proposal near line 90

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact. The first case must exclude undefined transitions for which the third case starts the second machine.

~~~tex
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

### Proposal near line 119

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact. The first case must exclude undefined transitions for which the third case starts the second machine.

~~~tex
            edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

### Proposal near line 34

The first case must exclude undefined transitions for which the third case starts the second machine.

~~~tex
\[\delta''(q,\sigma) =
    \begin{cases}
      \delta(q,\sigma) & \text{যদি $q \in Q$ এবং $\delta(q,\sigma)$ সংজ্ঞায়িত হয়}\\
      \delta'(q,\sigma) & \text{যদি $q \in Q'$}\\
      \tuple{q_0', \sigma, \TMstay} & \text{যদি $q \in Q$ এবং
      $\delta(q,\sigma)$ অসংজ্ঞায়িত হয়}
    \end{cases}\]
~~~

## content/turing-machines/machines-computations/configuration.tex

### Proposal near line 51

The head starts at position 1 even when the input string is empty. Expose one blank past the left marker.

~~~tex
\tuple{\TMendtape \frown I, 1, q_0}.
\]
ইনপুটটি শূন্য প্রতীকক্রম হলে আরম্ভিক কনফিগারেশন হলো
\[
  \tuple{\TMendtape \frown \TMblank, 1, q_0}.
\]
~~~

## content/turing-machines/machines-computations/disciplined-machines.tex

### Proposal near line 62

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact.

~~~tex
           edge [loop below] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

## content/turing-machines/machines-computations/representing-tms.tex

### Proposal near line 178

The preceding paragraph lists new state, symbol, direction. Check the three actual instructions, excluding phantom spacing.

~~~tex
\multicolumn{1}{l|}{\TMtrans{q_1}{\TMstroke}{\TMright}}
~~~

### Proposal near line 180

The preceding paragraph lists new state, symbol, direction. Check the three actual instructions, excluding phantom spacing.

~~~tex
\multicolumn{1}{l|}{\TMtrans{q_1}{\TMblank}{\TMright}}
~~~

### Proposal near line 181

The preceding paragraph lists new state, symbol, direction. Check the three actual instructions, excluding phantom spacing.

~~~tex
\multicolumn{1}{l|}{\TMtrans{q_0}{\TMstroke}{\TMright}}
~~~

## content/turing-machines/machines-computations/unary-numbers.tex

### Proposal near line 54

In A, a stroke calls for another step right in A. Only the blank sends the head to B after writing a stroke. Keep the separate B loop intact.

~~~tex
           edge [loop above] node {\TMtrans{\TMstroke}{\TMstroke}{\TMright}} (A)
~~~

## content/turing-machines/undecidability/representing-tms.tex

### Proposal near line 133

The left transition writes in the originally scanned cell. The countermodel uses its own successor at both arguments. The converse concerns the strengthened theory.

~~~tex
\begin{align*}
& \lforall[x][\lforall[y][
    ((\Obj Q_{q_i}(x', y) \land \Obj S_{\sigma}(x', y)) \lif {}]]\\
& \qquad   (\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land
!A(x', y))) \land {}\\
& \lforall[y][((\Obj Q_{q_i}(\num{0}, y) \land \Obj S_{\sigma}(\num{0},
    y)) \lif {}]\\
& \qquad (\Obj Q_{q_j}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0},
  y') \land !A(\num{0}, y)))
\end{align*}
~~~

## content/turing-machines/undecidability/trakhtenbrot.tex

### Proposal near line 195

The left transition writes in the originally scanned cell. The countermodel uses its own successor at both arguments. The converse concerns the strengthened theory.

~~~tex
$!T'(M,w)\land !E(M,w)$
~~~

### Proposal near line 183

The exercise asks for satisfaction of the strengthened theory together with the halting sentence.

~~~tex
$\Sat{M'}{!T'(M,w)\land !E(M,w)}$
~~~

### Proposal near line 112

A left move preserves cells other than the original one and must also establish the fresh-time condition on both branches.

~~~tex
\begin{align*}
& \lforall[x][\lforall[y][
    ((\Obj Q_{q_i}(x', y) \land \Obj S_{\sigma}(x', y)) \lif {}]]\\
& \qquad   (\Obj Q_{q_j}(x, y') \land \Obj S_{\sigma'}(x', y') \land
!A(x', y) \land !B(y'))) \land {}\\
& \lforall[y][((\Obj Q_{q_i}(\num{0}, y) \land \Obj S_{\sigma}(\num{0},
    y)) \lif {}]\\
& \qquad (\Obj Q_{q_j}(\num{0}, y') \land \Obj S_{\sigma'}(\num{0},
  y') \land !A(\num{0}, y) \land !B(y')))
\end{align*}
~~~

### Proposal near line 69

The left transition writes in the originally scanned cell. The countermodel uses its own successor at both arguments. The converse concerns the strengthened theory.

~~~tex
$\Assign{\prime}{M''}(0)=\Assign{\prime}{M''}(1)=1$
~~~

### Proposal near line 67

The only state of this machine is q0.

~~~tex
$\delta(q_0,\TMblank)=\tuple{q_0,\TMblank,\TMstay}$
~~~

### Proposal near line 34

The endpoint of the finite model must be later than the last step.

~~~tex
$n$ হলো $k+1$ ও
  $w$-এর দৈর্ঘ্যের মধ্যে বড়টি
~~~

### Proposal near line 177

The modified theory forbids self-predecessors at times up to and including the last step. n exceeds k and contains the whole finite input.

~~~tex
\max(k+1,\len{w})
~~~

## content/turing-machines/undecidability/verification.tex

### Proposal near line 120

The induction step from time n to n plus one must include n equal to zero.

~~~tex
$n\ge 0$
~~~

### Proposal near line 50

M denotes the machine in this configuration.

~~~tex
$M$
~~~

### Proposal near line 93

The halting witness is the stated pair q and sigma. Use distinct bound symbols in the disjunction and the object-language symbol predicate in both places.

~~~tex
কারণ $\tuple{q,\sigma}\in X$, তাই
$\Obj Q_q(\num{m},\num{n})\land\Obj S_\sigma(\num{m},\num{n})
\Entails \bigvee_{\tuple{q',\sigma'}\in X}
(\Obj Q_{q'}(\num{m},\num{n})\land
\Obj S_{\sigma'}(\num{m},\num{n}))$।
~~~

### Proposal near line 203

On a left move the head ends at l. The written cell is m, the successor of l when m is positive. Other symbols are unchanged.

~~~tex
!A(x', y)
~~~

### Proposal near line 213

On a left move the head ends at l. The written cell is m, the successor of l when m is positive. Other symbols are unchanged.

~~~tex
!A(\num{l}', \num{n})
~~~

### Proposal near line 204

Use the selected transition q to q prime also in the boundary case.

~~~tex
\Obj Q_{q}
~~~

### Proposal near line 206

Use the selected transition q to q prime also in the boundary case.

~~~tex
\Obj Q_{q'}
~~~

### Proposal near line 244

The exercise instantiates the formula with the numerals for m and n.

~~~tex
$!A(\num{m}, \num{n})$
~~~

### Proposal near line 161

The preceding conjunct supplies the written symbol. The explanatory paragraph explicitly omits m from the list of old symbols at the next time.

~~~tex
\bigwedge_{0\le i\le k,\,i\ne m}\Obj S_{\sigma_i}(\num{i}, \num{n}')
~~~

### Proposal near line 221

The preceding conjunct supplies the written symbol. The explanatory paragraph explicitly omits m from the list of old symbols at the next time.

~~~tex
\bigwedge_{0\le i\le k,\,i\ne m}\Obj S_{\sigma_i}(\num{i}, \num{n}')
~~~

### Proposal near line 108

The lemma must cover the last reached configuration, including a run that halts at time zero. Only nonhalting configurations need a next step.

~~~tex
প্রতিটি~$n$-এর জন্য, $M$ যদি $n$-তম ধাপের আগে না থামে, তবে
~~~

### Proposal near line 231

The lemma must cover the last reached configuration, including a run that halts at time zero. Only nonhalting configurations need a next step.

~~~tex
আমরা দেখিয়েছি যে গণনাটি যে সময়~$n$ পর্যন্ত পৌঁছায়, সেই প্রতিটি~$n$-এর জন্য
~~~
