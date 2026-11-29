# A sharp cyclic-repair barrier for three-term progression-free sets

Research note on Erdős #142 · 29 November 2026

Let an *ordinary* three-term progression in \([0,q-1]\) mean three distinct
integers \(a,b,c\) with \(a+c=2b\). A *cyclic* progression means three
distinct residues satisfying the same equation modulo \(q\). An ordinary
progression-free set may contain cyclic progressions created by wraparound.
Deleting one point from every such triple repairs it into a cyclic
progression-free set.

This note proves that the elementary repair method has an exact worst-case
retention factor of \(1/2\). The result closes one proposed route for
transferring interval extremizers to a cyclic group without a constant loss.
It does not determine \(r_3(N)\).

## The universal factor and an infinite sharp family

**Theorem.** Let \(q\) be odd.

1. Every ordinary three-term-progression-free set
   \(A\subseteq[0,q-1]\) contains a cyclic three-term-progression-free
   subset of size at least \(\lceil |A|/2\rceil\).
2. For every even \(m\ge2\), put
   \[
     q_m=\frac{3^m+1}{2},\qquad
     C_m=\left\{\sum_{i=0}^{m-1}\epsilon_i3^i:
                    \epsilon_i\in\{0,1\}\right\}.
   \]
   The set \(C_m\subseteq[0,q_m-1]\) is ordinary
   three-term-progression-free and has \(2^m\) points. Every cyclic
   progression-free subset of \(C_m\) has at most \(2^{m-1}\) points.
   Both halves of size \(2^{m-1}\), obtained by fixing the leading ternary
   digit, are cyclic progression-free.
3. Let \(L\ge1\), \(M=2L+1\), and let
   \(B\subseteq[0,L-1]\) be any ordinary three-term-progression-free set.
   With \(Q=Mq_m\), the amplified set
   \[
     A_{m,B}=\{Mc+b:c\in C_m,\ b\in B\}\subseteq[0,Q-1]
   \]
   is ordinary three-term-progression-free and has \(2^m|B|\) points.
   Its largest cyclic progression-free subset modulo \(Q\) has exactly
   \(2^{m-1}|B|\) points.

Consequently exactly half the points of \(C_m\) must be deleted. No argument
that merely deletes points to remove modular wraparound triples can guarantee
a retention factor larger than \(1/2\) for all ordinary progression-free
sets.

### Proof of the lower guarantee

Write \(q=2h-1\). Partition the interval into
\([0,h-1]\) and \([h,q-1]\). One part contains at least
\(\lceil|A|/2\rceil\) points of \(A\). Each part has diameter at most
\((q-1)/2\). If three representatives in one part satisfy
\(a+c=2b\pmod q\), then
\[
 |a+c-2b|\le q-1.
\]
The only multiple of \(q\) in this range is zero. The congruence is therefore
an ordinary equality, which is excluded by the hypothesis on \(A\).

### The ternary set is ordinary progression-free

Suppose \(a,c,b\in C_m\) and \(a+c=2b\) over the integers. Reduction modulo
three shows that their lowest ternary digits are all zero or all one.
Subtract those equal digits and divide by three. Repeating this at every
digit gives \(a=b=c\). Thus there is no nonconstant ordinary progression.

### Complement pairs and digit rotation

For \(x\in C_m\), define
\[
 \bar x=q_m-1-x,\qquad
 \phi(x)=3x+1\pmod {q_m}.
\]
The number \(q_m-1=(3^m-1)/2\) has \(m\) ternary digits all equal to one.
The complement map therefore replaces every digit \(\epsilon_i\) by
\(1-\epsilon_i\) and preserves \(C_m\).

Since \(3^m=-1\pmod {q_m}\), the map \(\phi\) acts on the digit vector by
\[
 (\epsilon_0,\ldots,\epsilon_{m-1})
 \longmapsto
 (1-\epsilon_{m-1},\epsilon_0,\ldots,\epsilon_{m-2}).
\]
It is a permutation of \(C_m\) and commutes with complementation. It
therefore permutes the \(2^{m-1}\) unordered complement pairs
\(\{x,\bar x\}\).

There are two cyclic progressions
\[
 \bar x,\ x,\ \phi(x)
 \quad\hbox{and}\quad
 x,\ \bar x,\ \phi(\bar x),
\]
because
\[
 \bar x+\phi(x)-2x\equiv0,\qquad
 x+\phi(\bar x)-2\bar x\equiv0\pmod {q_m}.
\]
Their elements are distinct. In particular, \(x=\bar x\) or
\(\phi(x)=x\) would force \(2x=q_m-1\). The right side has all ternary
digits equal to one, while doubling a number whose digits are zero or one
has only digits zero or two. The remaining collision
\(\phi(x)=\bar x\) would force
\[
 x=\frac{3^m-1}{4}
   =2\sum_{j=0}^{m/2-1}3^{2j},
\]
whose ternary representation contains the digit two.

Let \(S\subseteq C_m\) be cyclic progression-free. If both elements of a
complement pair \(P\) lie in \(S\), the two displayed progressions force
both elements of the distinct pair \(\phi(P)\) to lie outside \(S\).
Because \(\phi\) permutes the pairs, different doubly occupied pairs force
different empty pairs. If \(d,e,s\) denote the numbers of double, empty and
single pairs, then \(d\le e\), and hence
\[
 |S|=2d+s
     =2^{m-1}+d-e
     \le2^{m-1}.
\]

Finally, the points with leading ternary digit zero have maximum
\((3^{m-1}-1)/2\), which is less than \(q_m/2\). A cyclic midpoint equation
among them cannot wrap and would be an ordinary equation. This half of
\(C_m\) is cyclic progression-free. The other half is its translate by
\(3^{m-1}\) and has the same property.

### Amplification without losing density scale

Suppose three elements \(Mc_i+b_i\) of \(A_{m,B}\) form an ordinary
progression. Then
\[
 M(c_1+c_3-2c_2)=-(b_1+b_3-2b_2).
\]
The absolute value on the right is at most \(2(L-1)<M\), so both sides
vanish. The ordinary progression-free properties of \(C_m\) and \(B\)
then give \(c_1=c_2=c_3\) and \(b_1=b_2=b_3\).

Fix \(b\in B\). Multiplication by \(M\) and translation by \(b\) send
each of the two cyclic progressions attached to a complement pair in
\(C_m\) to a cyclic progression modulo
\(Q=Mq_m\). The complement-pair argument therefore shows that a cyclic
progression-free subset of \(A_{m,B}\) uses at most \(2^{m-1}\) points
from each \(b\)-fiber. Its total size is at most
\(2^{m-1}|B|=|A_{m,B}|/2\). The universal lower guarantee, applied
modulo the odd number \(Q\), supplies a cyclic progression-free subset
of that size.

Take \(m=2\), so \(q_m=5\), and take \(B\) from the preceding endpoint
lower-bound construction at length \(L\). Along
\(Q=5(2L+1)\), this gives
\[
 |A_{2,B}|
 \gg
 \frac{Q}{(\log Q)^{1/4}}
 \exp\!\left(-C_*\sqrt{\log Q}\right),
 \qquad
 C_*=2\sqrt{\log\frac{28}{17-6\sqrt2}}.
\]
Exactly half its points must still be deleted to remove all cyclic
three-term progressions. The repair obstruction therefore occurs at the
same scale, up to a constant factor, as the earlier endpoint lower bound.

## What exact interval extremizers do at small primes

For an interval extremizer \(A\subseteq[0,p-1]\), let \(\tau_p(A)\) be the
minimum number of its points meeting every cyclic wraparound triple. If
\(c_3(p)\) is the cyclic maximum, then
\[
 r_3(p)-c_3(p)\le \tau_p(A)\le\lfloor r_3(p)/2\rfloor.
\]
The lower bound follows because the undeleted set is cyclic progression-free.
The upper bound is the first part of the theorem.

The companion program enumerated every maximum interval set after translating
its least point to zero. Such a normalization loses no examples. The following
ranges are over all normalized extremizers.

| \(p\) | \(r_3(p)\) | Number of normalized extremizers | Minimum \(\tau_p\) | Maximum \(\tau_p\) |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 4 | 1 | 2 | 2 |
| 7 | 4 | 6 | 1 | 1 |
| 11 | 6 | 7 | 2 | 2 |
| 13 | 7 | 6 | 3 | 3 |
| 17 | 8 | 29 | 3 | 3 |
| 19 | 8 | 123 | 2 | 3 |
| 23 | 9 | 170 | 3 | 4 |
| 29 | 11 | 70 | 3 | 5 |
| 31 | 12 | 10 | 4 | 5 |
| 37 | 14 | 2 | 6 | 6 |
| 41 | 16 | 1 | 8 | 8 |
| 43 | 16 | 10 | 7 | 8 |

At \(p=41\), the unique normalized extremizer is \(C_4\). It attains the
worst possible repair loss of one half. This is a finite extremal obstruction.
The theorem supplies an infinite obstruction among large progression-free
sets. The unamplified sets \(C_m\) have size
\(q_m^{\log_3 2+o(1)}\), while the amplified construction reaches the
earlier endpoint lower-bound scale. This still does not show that asymptotic
interval extremizers require a constant repair loss.

## Reproduction and remaining route

Run \`python3 wrap_metrics.py\`. The program verifies the complement-pair
permutation and the two wraparound progressions for \(m=2,4,6,8\). It also
enumerates the normalized extremizers and solves their wrap-triple
vertex-cover problem exactly through \(p=43\). An independent exhaustive
subset check verified every reported cover number through \(p=17\).

The surviving cyclic approach would need an extremizer-specific theorem.
It would have to prove that interval maximizers near the unknown asymptotic
scale behave unlike \(C_m\), so that their wraparound hypergraph has a
vertex cover of size \(o(r_3(N))\). Neither the exact data nor the general
progression-free hypothesis provides such a statement.

[Erdős #142 and its statement review](https://lefttosolve.com/p/Erdos142.erdos_142)
· [Previous localization note](https://github.com/lucasfreund2-cmd/open-math-agents/tree/f338bcc6e8fb1534e3c4a198033cbabe24f7a3ba/research/erdos142-localization)
