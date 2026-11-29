# Stability under sparse deletions and variation across dyadic scales

Erdős problem 142 asks for an independently specified asymptotic equivalent for the largest size \(r_k(N)\) of a subset of \([0,N-1]\) free of nonconstant \(k\)-term arithmetic progressions. Throughout, \(k\ge3\) is fixed. For a set \(E\) of integers, write \(r_k(E)\) for the largest size inside \(E\). Set \(r_k(0)=0\).

## Deleting prescribed positions

For every \(F\subseteq[0,N-1]\) of size \(1\le m\le N\),
\[
  0\le r_k(N)-r_k([0,N-1]\setminus F)
  \le r_k(m-1)+r_k(m).
\]
In particular, uniformly whenever \(m=o(N)\), the largest progression-free set left after the deletion has size \((1-o(1))r_k(N)\).

**Proof.** Fix any maximizer \(A\) and choose a uniform integer shift \(t\) in \([0,m-1]\). At most \(r_k(m-1)\) points of \(A+t\) cross the right endpoint. Each \(f\in F\) belongs to \(A+t\) for at most \(r_k(m)\) possible shifts, since its preimages belong to \(A\cap[f-m+1,f]\). The expected number of forbidden hits is at most \(m\,r_k(m)/m\). A shift costing at most their sum exists. All its surviving points are still progression-free.

To see why the relative loss tends to zero, put \(q=\lfloor N/(2m)\rfloor\). If \(q\ge1\), take a maximizer \(B\) in \([0,m-1]\) and a maximizer \(C\) in \([0,q-1]\). Then \(2mC+B\subseteq[0,N-1]\) has size \(r_k(q)r_k(m)\) and is \(k\)-free. Indeed, in any progression every consecutive second difference of the low digits is divisible by \(2m\) and has absolute value at most \(2m-2\). Hence the low digits form an ordinary progression and are constant by the choice of \(B\). The same now holds for the high digits. This yields the uniform finite bound
\[
 \frac{r_k(N)-r_k([0,N-1]\setminus F)}{r_k(N)}
 \le \frac{2}{r_k(\lfloor N/(2m)\rfloor)} .
\]
Here \(r_k(q)\to\infty\), for example by taking powers of three. For \(F=\varnothing\) the loss is zero.

In particular, setting \(F=A\) yields a disjoint translated and trimmed copy of size \((1-o(1))|A|\), since \(r_k(N)=o(N)\) by Szemerédi's theorem. Repeating with \(F\) the union of previous copies constructs any \(t=o(N/r_k(N))\) pairwise disjoint copies, all of size \((1-o(1))r_k(N)\). The same relative error bound holds uniformly by putting \(m\le t r_k(N)\).

## A scale comparison for the actual maximum

Let \(d_j=r_k(2^j)/2^j\). For a large integer \(J\), take \(w=\lfloor J^{1/4}\rfloor\) and \(\eta=J^{-1/8}\). With at most \(O(J^{7/8})\) exceptions among \(J\le j<2J\), one has
\[
 2^h e^{-\eta}r_k(2^{j-h})\le r_k(2^j)\le 2^h r_k(2^{j-h})
 \qquad (0\le h\le w).
\]
This compares the unknown maximum with its value up to \(2^w\) times lower in scale. It also describes the distribution of actual maximizers at the good indices.

**Proof.** Splitting a dyadic interval into halves gives \(d_{j+1}\le d_j\). The classical Behrend bound gives \(-\log d_j=O(\sqrt j)\), since a three-free set is also \(k\)-free. In the sum
\[
 \sum_{J\le j<2J}\log(d_{j-w}/d_j)
\]
each nonnegative one-step log loss occurs at most \(w\) times. The sum is at most \(w\log(d_0/d_{2J})=O(J^{3/4})\). Thus at most \(O(J^{7/8})\) terms exceed \(\eta\). The scale comparison at every shorter lag follows from monotonicity. Taking consecutive bands \([2^u,2^{u+1})\) shows the exceptional dyadic exponents have natural density zero.

For such a good \(j\), let \(A\) have at least \((1-\zeta)r_k(2^j)\) points, with \(0\le\zeta<1\), and be \(k\)-free. Consider **any** partition of \([0,2^j-1]\) into \(2^h\) ordinary progressions of length \(2^{j-h}\), \(h\le w\). Each part contains at most \(r_k(2^{j-h})\) points of \(A\). Its share of \(|A|\) is therefore at most \(2^{-h}e^\eta/(1-\zeta)\). The total variation distance between the occupancy distribution on the parts and the uniform distribution is at most \(e^\eta/(1-\zeta)-1\), by summing the positive deviations. This applies simultaneously to partitions into consecutive intervals and into residue classes.

## Testing the exchange argument at three terms

For any inclusion-maximal three-free \(A\) with \(a=|A|<N\), every outside point completes an incumbent pair to a progression. Each pair has at most three completions. Thus \(N-a\le3\binom a2\), which already implies the earlier conditional capacity inequality strictly. It cannot force a particular proportion of challengers to have singleton conflicts.

The singleton pattern can nevertheless occur in large disjoint families for **every exact maximizer**. If \(N\ge32\) and \(a=r_3(N)\le N/128\), there are more than \(N/(128a)\) disjoint three-free sets \(X_i\) outside \(A\), each of size at least \(a/4\). For each \(X_i\) at least \(|X_i|/2\) distinct members of \(A\) are endpoints of progressions whose other two points lie in \(X_i\).

Reflect the interval if necessary so at least half of \(A\) lies in its lower half (use \(b\le\lfloor(N-1)/2\rfloor\)). A single residue class modulo three there contains a set \(B\subseteq A\) of size at least \(a/6\). With \(D\) initially \(A\), consider shifts \(1\le s\le\lfloor N/4\rfloor\) coprime to three. There are at least \(N/8\) such shifts. For each \(b\in B\), both \(b+s,b+2s\) lie in the interval. At most \(2|D|\) shifts place one of them in \(D\). While \(|D|\le N/64\), some shift thus retains at least \(3|B|/4\) centers \(B'\). Put \(X=(B'+s)\cup(B'+2s)\). Its two translates occupy different residue classes. A three-term progression visiting both classes would visit the third class as well. Within either class the set is a translate of \(B'\). Hence \(X\) is three-free, has size \(2|B'|\ge a/4\), and the progressions \(b,b+s,b+2s\) have disjoint pairs of challenger points. Add \(X\) to \(D\) and repeat until \(|D|>N/64\). The challengers cover more than \(N/64-a\ge N/128\) points. Each has size at most \(a\), proving the claimed count. These challengers are unions of two translates and can have additional conflicts.

One can also insist that each challenger be contained in a **single affine image** of an exact maximizer. The following weaker constants permit a proof for every fixed \(k\). For large \(N\), there are \(\Omega_k(N/a)\) disjoint \(k\)-free challengers of size \(\Omega_k(a)\), each having at least \(|X|/(k-1)\) distinct incumbent points that each complete a \(k\)-term progression with \(k-1\) of its points. Here \(a=r_k(N)\).

To prove this, put \(L=\lfloor N/10\rfloor\). Four copies of a maximizer on \([0,L-1]\) at offsets \(2L\{0,1,3,4\}\) fit in the interval and are jointly \(k\)-free by the digit argument above: the four high digits already avoid every three-term progression. Thus \(r_k(L)\le a/4\). At least \(a/2\) members of \(A\) are at distance at least \(L\) from both endpoints. For each \(y\in[0,N-1]\setminus A\), maximum size supplies an ordinary progression through \(y\) with the remaining \(k-1\) points in \(A\). Fix one such progression for each \(y\).

Take a prime \(2N<p<4N\) and a uniform affine permutation \(g\) of \(\mathbb F_p\). Fix an interior \(b\in A\) and condition on \(g(y)=b\). The common difference of the image of the chosen progression is uniform among nonzero residues. At least \(N/(6k)\) signed differences satisfy \(0<|d|\le\lfloor L/(k-1)\rfloor\) for sufficiently large \(N\), giving ordinary interval progressions. If \(D\) is the set of forbidden points (initially \(A\)), at most \((k-1)|D|\) of the differences put any of the other points in \(D\): each nonzero offset along the progression is invertible modulo \(p\). While \(|D|\le N/(100k^2)\), at least \(N/(8k)\) differences remain. For distinct \(y\), the conditions \(g(y)=b\) are disjoint. Summing their probabilities, \(b\) is witnessed by \(k-1\) members of \(g(A)\cap([0,N-1]\setminus D)\) with probability at least \(1/(160k)\), using \(a=o(N)\). The expected number of distinct such \(b\) is at least \(a/(320k)\).

Write \(W=|g(A)\cap([0,N-1]\setminus D)|\). The one- and two-point marginals of a random affine permutation give \(\mathbb EW\ge a/5\) and \(\operatorname{Var}W\le a\): the distinct image indicators for membership in the fixed available set are negatively correlated. Hence \(\Pr(W<a/10)\le 100/a\). Discarding these outcomes costs at most 100 from the preceding expectation. For all sufficiently large \(a\) there is a single remaining map with at least \(m=\lfloor a/(1000k^2)\rfloor\) distinct witnessed incumbents. Choose \(m\) of them, collect their required points, and pad from the available image to exactly \((k-1)m\) points. This challenger is \(k\)-free since the original interval set embeds without modular progressions at \(p>2N\). Adjoin it to \(D\) and repeat until \(|D|>N/(100k^2)\). Since \(a=o(N)\), the claimed order of the packing follows. The result concerns subsets of affine images. It supplies no assertion about the fraction of an arbitrary, preselected packing that has the indicated property.

## An upper-bound attempt using local linear inequalities

Suppose one optimizes real variables \(z_1,\ldots,z_N\), imposing every valid linear inequality on the membership indicators in every set of at most \(m\) chosen positions. Thus on each such set \(T\) the vector must belong to the convex hull of incidence vectors of \(k\)-free subsets of \(T\). Even this relaxation has optimum at least \(3Nr_k(m)/(16m)\). The argument is a weighted version of the arbitrary-set transfer underlying the theorem of [Komlós, Sulyok and Szemerédi](https://www.researchwithrutgers.org/en/publications/linear-problems-in-combinatorial-number-theory/).

On the circle of circumference \(2m\), put open arcs of length \(1/2\) centered at each member of an optimal \(k\)-free subset of \([1,m]\). Send \(n\in T\) to \(n\theta+\xi\) with independent uniform circle variables \(\theta,\xi\). Keep \(n\) if it lies in a chosen arc and is the only point of \(T\) in that arc. Two distinct images are independent uniform circle points (the defining integer linear map on the two-dimensional torus is surjective). Conditional on the first image occupying a particular arc, each other image collides with it with probability \(1/(4m)\). The union bound thus gives each position retention probability at least \(3r_k(m)/(16m)\).

The retained positions are \(k\)-free: the second differences of their arc centers along a putative progression are integers within strictly less than one of multiples of \(2m\). They are multiples of \(2m\), and their absolute values are at most \(2m-2\), so all are zero. The centers form an ordinary progression, hence all coincide by the choice of centers. Uniqueness of the retained point in each arc excludes this. Independently thinning each position when necessary makes every marginal exactly \(3r_k(m)/(16m)\). This realizes the constant vector on each \(T\) separately and proves its feasibility. Partitioning the interval into blocks also gives the matching upper estimate \(\lceil N/m\rceil r_k(m)\) for the relaxation's optimum. These conclusions are for linear inequalities on single-position variables. Joint variables can impose further consistency between the local laws.

## The remaining quantitative gap

Even at a good dyadic scale the comparison still needs the unknown smaller-scale maximum. For instance the independent model functions \(N\exp[-(\log N)^\beta]\), \(1/6<\beta<1/2\), all have decreasing density, satisfy the interval splitting and the \(2mn\) digit-product inequalities at large scales, and fit between the known three-term exponent scales. For the product inequality use the concavity gap \(x^\beta+y^\beta-(x+y)^\beta\), which grows without bound as \(\min(x,y)\to\infty\). Distinct choices have divergent ratios. A ratio-one formula for \(r_3(N)\) needs an independently determined value of \(\log(N/r_3(N))\) to additive \(o(1)\). The estimates here leave that value undetermined.

The [finite checker](check_deletions.py) tests the shift-average and digit-product inequalities for \(k=3,4,5\) through \(N=12\), over 338,807 pairs of maximizers and nonempty forbidden sets. The general statements have written proofs. Independent external review and Lean formalization remain outstanding.

[Problem statement](https://lefttosolve.com/p/Erdos142.erdos_142) · [Elsholtz, Hunter, Proske and Sauermann, Theorem 1.1](https://arxiv.org/html/2406.12290v1) · [Raghavan, Theorem 1.4](https://arxiv.org/html/2603.27045v3) · [Earlier exchange argument](README.md).
