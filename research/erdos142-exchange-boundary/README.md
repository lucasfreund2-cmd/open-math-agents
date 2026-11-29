# An exchange boundary forced by exact progression-free extremizers

Research note on Erdős #142 · 29 November 2026

Let \(r_k(N)\) be the maximum size of a subset of
\([N]=\{1,\ldots,N\}\) containing no nonconstant \(k\)-term arithmetic
progression. This note derives a structural condition satisfied by every
set attaining \(r_k(N)\), for every fixed \(k\ge3\).

The condition produces a large disjoint progression-free challenger and a
Hall matching from that challenger back into the extremizer. It is genuinely
specific to maximum sets. It does not give an asymptotic formula for
\(r_k(N)\).

## The exchange theorem

**Theorem.** Fix \(k\ge3\). Let \(A\subseteq[N]\) be \(k\)-term
progression-free and suppose \(|A|=r_k(N)=a\). There is a
\(k\)-term-progression-free set \(X\subseteq[N]\setminus A\) such that
\[
 |X|\ge
 \left\lceil\frac{a(N-a)}{2N+1}\right\rceil.
\]
For every \(Y\subseteq X\), form a hypergraph \(\mathcal H_Y\) on vertex
set \(A\). Its edges are
\[
 P\cap A,
\]
where \(P\) ranges over the nonconstant \(k\)-term progressions contained
in \(A\cup Y\). Every edge is nonempty and has at most \(k-1\) vertices.
Then
\[
 \tau(\mathcal H_Y)\ge |Y|,
\]
where \(\tau\) is the minimum vertex-cover number.

Consequently the bipartite incidence graph between \(X\) and \(A\), joining
\(x\in X\) to every \(a\in A\) that occurs with \(x\) in a mixed progression
inside \(A\cup X\), has a matching saturating \(X\).

There is also a collection of at least
\[
 \frac{|X|}{k-1}
\]
mixed progressions whose intersections with \(A\) are pairwise disjoint.

Since Szemerédi's theorem gives \(r_k(N)=o(N)\) for fixed \(k\), the
challenger satisfies
\[
 |X|\ge\left(\frac12-o(1)\right)r_k(N).
\]

**Packing corollary.** There are pairwise disjoint progression-free
challengers \(X_1,\ldots,X_t\subseteq[N]\setminus A\) such that
\[
 t>\frac{N-a}{2a},\qquad
 |X_i|\ge\frac{a(N-a)}{2(2N+1)}
\]
for every \(i\), and
\[
 \left|\bigcup_{i=1}^t X_i\right|>\frac{N-a}{2}.
\]
Every \(X_i\) separately satisfies the vertex-cover and Hall-matching
conclusions of the theorem. Thus, asymptotically, there are more than
\((1/2-o(1))N/a\) disjoint challengers of size
\((1/4-o(1))a\).

## Constructing the challenger

Put \(p=2N+1\) and regard \(A\) as a subset of the cyclic group
\(\mathbb Z/p\mathbb Z\). It is cyclically \(k\)-term-progression-free.
Indeed, if representatives \(a_0,\ldots,a_{k-1}\in[N]\) formed a cyclic
progression, every consecutive second difference would be divisible by
\(p\). Its absolute value is at most \(2(N-1)<p\), so it would vanish over
the integers. The representatives would form an ordinary nonconstant
progression in \(A\).

Choose a unit \(u\) modulo \(p\) and \(v\in\mathbb Z/p\mathbb Z\), and put
\[
 g(A)=uA+v.
\]
The affine image is cyclically progression-free. Define
\[
 X_g=g(A)\cap([N]\setminus A).
\]
It is an ordinary progression-free set disjoint from \(A\).

Choose \(u\) and \(v\) uniformly. For every fixed point of \(A\), its image
is uniform modulo \(p\), because \(v\) is uniform. Affine maps with unit
slope are injective, so
\[
 \mathbb E|X_g|
 =\frac{|A|\,|[N]\setminus A|}{p}
 =\frac{a(N-a)}{2N+1}.
\]
Some affine map therefore supplies the stated \(X\).

The same average gives an abundance statement. Put
\(\mu=a(N-a)/(2N+1)\). At least
\[
 \frac{\mu}{2a-\mu}
\]
of all affine maps have \(|X_g|\ge\mu/2\). For fixed \(k\) this proportion
is \(1/3-o(1)\), and each such challenger has
\((1/4-o(1))a\) points.

For the packing corollary, start with \(R=[N]\setminus A\). While
\(|R|\ge(N-a)/2\), affine averaging supplies a map \(g\) with
\[
 |g(A)\cap R|\ge\frac{a|R|}{2N+1}
              \ge\frac{a(N-a)}{2(2N+1)}.
\]
Take this intersection as the next \(X_i\) and delete it from \(R\).
The sets are disjoint and individually progression-free. At termination
their union has more than \((N-a)/2\) points. Since no \(X_i\) has more
than \(a\) points, the number of sets is greater than
\((N-a)/(2a)\).

## Why exact maximality forces expansion

Fix \(Y\subseteq X\), and suppose \(D\subseteq A\) meets every edge of
\(\mathcal H_Y\). Both \(A\) and \(Y\) are progression-free. Every
progression in \(A\cup Y\) is therefore mixed, and its intersection with
\(A\) is an edge of \(\mathcal H_Y\). It follows that
\[
 (A\setminus D)\cup Y
\]
is progression-free. Maximal cardinality of \(A\) gives
\[
 a-|D|+|Y|\le a.
\]
Thus \(|D|\ge|Y|\), proving the vertex-cover inequality.

Let \(G\) be the bipartite incidence graph in the theorem. For any
\(Y\subseteq X\), its neighborhood \(N_G(Y)\) contains every \(A\)-vertex
of every edge of \(\mathcal H_Y\). It is a vertex cover, so
\[
 |N_G(Y)|\ge\tau(\mathcal H_Y)\ge|Y|.
\]
Hall's theorem gives a matching saturating \(X\).

Finally, take a maximal family of edges of \(\mathcal H_X\) that are
pairwise disjoint in \(A\). Their union is a vertex cover, since any edge
disjoint from it could be added. Every edge has at most \(k-1\) vertices.
If the family has \(m\) members, then
\[
 |X|\le\tau(\mathcal H_X)\le(k-1)m,
\]
which proves the disjoint-conflict bound.

## Exact three-term checks

For \(k=3\), the companion checker selects one exact interval maximizer,
enumerates every affine map with unit slope modulo \(2N+1\), and calculates
the conflict vertex-cover number. The matching assertion is checked
directly for every distinct challenger.

| \(N\) | \(r_3(N)\) | Mean \(\mu\) | Largest \(|X_g|\) | Cover range at largest size |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 4 | 0.941 | 3 | 3 |
| 10 | 5 | 1.190 | 3 | 3–4 |
| 12 | 6 | 1.440 | 4 | 4 |
| 14 | 8 | 1.655 | 4 | 6 |
| 16 | 8 | 1.939 | 6 | 6 |
| 18 | 8 | 2.162 | 6 | 6–7 |
| 20 | 9 | 2.415 | 6 | 7–8 |
| 22 | 9 | 2.600 | 7 | 7–8 |
| 24 | 10 | 2.857 | 7 | 8–9 |
| 26 | 11 | 3.113 | 8 | 10 |
| 28 | 11 | 3.281 | 9 | 9 |
| 30 | 12 | 3.541 | 8 | 12 |

The cover number can substantially exceed the challenger size. At
\(N=30\), each largest challenger found against the selected extremizer
requires deleting all twelve incumbent points before it can be inserted
wholesale.

The same program independently obtains the exact maxima at
\((N,k)=(10,4),(12,4),(10,5),(12,5)\), enumerates every distinct affine
challenger, and verifies both the cover inequality and the saturating
matching. These checks exercise hyperedges with more than two incumbent
vertices. It also runs the greedy disjoint-packing construction at
\(N=10,14,18,22,26,30\), checking the averaging inequality, disjointness,
cover bound and matching at every step.

## The first arithmetic overlap dichotomy

Specialize to \(k=3\). For a challenger \(X\), let \(S_X\subseteq A\)
be the incumbent points that form a progression with two points of \(X\).
These are exactly the singleton edges of \(\mathcal H_X\). After deleting
all pair edges already met by \(S_X\), let \(G_X\) be the graph on
\(A\setminus S_X\) formed by the remaining two-incumbent, one-challenger
progressions. Then
\[
 \tau(\mathcal H_X)=|S_X|+\tau(G_X)\ge |X|.
\]
It follows that every challenger satisfies at least one of
\[
 |S_X|\ge\frac{|X|}{2},
 \qquad\hbox{or}\qquad
 \nu(G_X)>\frac{|X|}{4},
\]
where \(\nu\) is matching number. For the second alternative, take a
maximal matching in \(G_X\). Its endpoints form a vertex cover, so
\(\tau(G_X)\le2\nu(G_X)\).

Apply this to the disjoint packing \(X_1,\ldots,X_t\), and put
\[
 s=\frac{a(N-a)}{2(2N+1)}.
\]
If at least \(t/2\) challengers use the matching alternative, their
pairwise disjoint incumbent-pair matchings demand more than \(ts/8\)
pair slots. A fixed incumbent pair has at most three possible third
points that complete it to a three-term progression. Since the
challengers are disjoint, that pair can be used by at most three of them.
Consequently
\[
 \frac{ts}{8}<3\binom a2.
\]
Using \(t>(N-a)/(2a)\) gives the explicit necessary inequality
\[
 a(a-1)>\frac{(N-a)^2}{48(2N+1)}.
\]
Thus either this square-root-scale inequality holds, or more than half
of the packed challengers have at least \(s/2\) distinct incumbent
points forced by progressions containing two challenger points.

This calculation identifies the active bottleneck. Pair completions can
only reproduce a lower bound of order \(\sqrt N\), far below the known
construction scale. Further progress must control the singleton branch,
where many disjoint challengers each create many progressions of the form
\(x,a,y\) with \(x,y\in X_i\) and \(a\in A\).

## What remains

The theorem supplies the requested extremizer-specific structure, but the
matchings themselves are compatible with large progression-free sets. The
packing corollary identifies the next quantitative target. One needs an
upper bound on how many disjoint large challengers can all satisfy the Hall
expansion inequalities against the same progression-free \(A\). Such a bound
must use the arithmetic overlap among their mixed progressions. Abstract
maximum-independent-set theory alone allows the exchange behavior proved
here.

[Erdős #142 and its statement review](https://lefttosolve.com/p/Erdos142.erdos_142)
· [Sharp cyclic-repair barrier](https://github.com/lucasfreund2-cmd/open-math-agents/tree/aa1b4734c2f6258f3d6d380aa911c3ca12a60777/research/erdos142-wrap-barrier)
