# How long can a progression witnessing a density increase be?

Research note on Erdős #142 · 29 November 2026

Write $[N]=\{1,\ldots,N\}$ and let $r_k(N)$ be the maximum size of a subset of $[N]$ with no nonconstant $k$-term arithmetic progression. For $A\subseteq[N]$, write $\delta_A=|A|/N$ and $d_A(P)=|A\cap P|/|P|$. A progression tested below is an ordinary arithmetic progression wholly in $[N]$. Its starting point and positive common difference may be chosen after seeing $A$. All asymptotics are for fixed $k\ge3$.

* For every sufficiently large $N$ there is a $k$-term-progression-free set with $|A|=(1/2+o(1))r_k(N)$ and $\sup_P|d_A(P)-\delta_A|=o(\delta_A^2)$ over progressions of length at least $N^{2/3+o(1)}$. Section 1 specifies the threshold. On a prime cyclic group an affine copy of an **exact cyclic maximizer** has the same flatness on all ordinary progressions in a fixed interval of representatives.
* There also exist three-term-progression-free sets of size $N^{1-o(1)}$ with this uniformity already at length $N^{1/2+o(1)}$. Section 2 quantifies their size in terms of the earlier endpoint bound.
* Conversely, every three-term-progression-free set of density $\delta=N^{-o(1)}$ admits an ordinary progression of length $N^{1/2-o(1)}$ on which its density grows by at least $\delta^2/16$. Section 3 includes the Fourier argument. Together these statements determine the exponent for a density gain of this size uniformly over the class of three-free sets of size $N^{1-o(1)}$.

In the first two assertions a single set works simultaneously for every progression above the indicated threshold. These statements leave the unrestricted asymptotic equivalent asked for in #142 open.

## 1. Uniformity while retaining half the optimum

Let $p$ be the least prime above $2N$, so $p=(2+o(1))N$ by the prime number theorem. Let $B\subseteq[N]$ attain $r_k(N)$. Viewed in $\mathbb F_p$, it has no $k$-term progression of nonzero step. Indeed, the integer second differences of any purported progression, using representatives in $B$, are multiples of $p$ of absolute value at most $2(N-1)$. They all vanish, so the representatives form an ordinary progression. A constant progression has zero step modulo $p$.

Put $\rho=|B|/p$. Choose independent uniform $u,v\in\mathbb F_p$ and retain $n\in[N]$ when $un+v\in B$. For $u\ne0$ the selected set $A$ is $k$-free. For distinct residues $n,n'$ the ordered pair $(un+v,un'+v)$ is uniform on $\mathbb F_p^2$: each ordered output specifies one pair $(u,v)$. Before excluding $u=0$ the membership indicators thus have mean $\rho$ and are pairwise independent. In what follows we use that unconditional distribution throughout.

For an integer threshold $2\le H\le N$ and a relative tolerance $0<\eta<1/2$ with $\eta H\ge32$, put $b=\lfloor\eta H/16\rfloor$. For every possible common difference $1\le d\le (N-1)/(H-1)$, split each residue class modulo $d$ along the whole integer line into consecutive disjoint packets of length $b$. Keep packets meeting $[N]$, including those crossing its endpoints. Per $d$ there are at most $N/b+2d$ packets. Summing in $d$ gives $O(N^2/(bH))$. A packet uses $b$ distinct residues modulo $p$ because $0<d<p$ and $b<p$. Its count has mean $\rho b$ and variance $\rho(1-\rho)b$. Chebyshev and the union bound show that the probability of some packet having a relative error greater than $\eta/4$ is
$$
 O\left(\frac{N^2}{\rho\eta^2 b^2 H}\right)
 = O\left(\frac{N^2}{\rho\eta^4 H^3}\right).
$$
For any $P$ of length $h\ge H$, the packets wholly contained in $P$ cover at least $h-2b$ terms. Those that meet $P$ cover at most $h+2b$ terms. Counts are nonnegative, so the two covers squeeze $d_A(P)$ between $\rho(1-\eta)$ and $\rho(1+\eta)$ whenever the packet tests pass. Counts on padded packets use the same affine membership function outside $[N]$.

Take $\eta=\rho^2/\log N$ and
$$
 H=\left\lceil N^{2/3}\rho^{-4}(\log N)^2\right\rceil.
$$
The Behrend three-free lower bound implies $\rho=N^{-o(1)}$ for every fixed $k\ge3$, since every three-free set is $k$-free. Hence $H=N^{2/3+o(1)}\le N$. The failure probability is $O(\rho^3/(\log N)^2)$, and the exceptional slope $u=0$ costs $1/p$. A successful choice exists. Taking $P=[N]$ gives $\delta_A=\rho(1+O(\eta))$, proving both the relative size assertion and the uniform $o(\delta_A^2)$ bound.

**Exact cyclic version.** Let $N=p$ be prime and start with an exact cyclic maximizer $B\subseteq\mathbb F_p$. Use representatives $[p]$, including $p$ for zero. The same proof works since every tested $d<p$ and every packet has length $b<p$. Its density $\rho$ is $p^{-o(1)}$, by embedding a three-free subset of $[\lfloor p/2\rfloor]$ into the group as above. A good nonzero slope induces a permutation of $[p]$ modulo $p$, so $|A|=|B|$ exactly and $A$ is itself a cyclic maximizer. The uniformity concerns ordinary progressions inside $[p]$. Equality between the cyclic and interval maxima is not assumed.

**Why one simple transfer loses half for three terms.** Suppose $p$ is an odd prime. Consider a set of representatives $D\subseteq[p]$ with the property that every modular midpoint triple in $D$ is already an ordinary integer midpoint triple. Then $|D|\le(p+1)/2$. Take $y=\min D$. Every pair of residues reflected about $y$ has midpoint $y$ modulo $p$. If both distinct residues were in $D$, their representatives would strictly exceed $y$ and could not have ordinary midpoint $y$. The $(p-1)/2$ reflection pairs therefore contribute at most one point each in addition to $y$. The interval $[1,(p+1)/2]$ attains the bound, since all integer second differences there have absolute value at most $p-1$. This proves optimality for a fixed domain that makes all midpoint equations lift to the integers. Exploiting only the triples present in an actual extremizer is a different possibility.

Exact enumeration gives the following cyclic and interval three-free maxima at representative primes. The companion script branches on successive point inclusions and uses the affine symmetry of the prime cyclic group to fix two points. Every prime from 5 through 47 is tested in the script.

| $p$ | $r_3(p)$ in the interval | Maximum in $\mathbb F_p$ |
| ---: | ---: | ---: |
| 5 | 4 | 2 |
| 13 | 7 | 4 |
| 19 | 8 | 6 |
| 31 | 12 | 8 |
| 37 | 14 | 10 |
| 41 | 16 | 9 |
| 47 | 16 | 10 |

The small-prime data illustrate the distinction between the two maxima and leave their asymptotic ratio undetermined.

## 2. Independent translations in residue classes reach the square-root exponent

Take a prime $\sqrt N\le q\le 2\sqrt N$, $M=\lfloor(q-1)/2\rfloor$, $v=\lceil N/q\rceil$, and $s=2v+1$. Select any nonempty $k$-free sets $B\subseteq[M]$, $C\subseteq[v]$. As in Section 1, they are free of nonzero-step cyclic $k$-term progressions modulo $q,s$, respectively. The second-difference proof does not require $s$ to be prime.

For each $r\in B$ independently choose a uniform translation $U_r$ modulo $s$. Write each $n\in[N]$ uniquely as $r+qj$ with $0\le r<q$. Put $n$ in $A$ when $r\in B$ and $j+U_r\in C\pmod s$. Every outcome is $k$-free. A $k$-term progression would project to a progression in $B$, so its positive common difference must be a multiple of $q$. Within its one residue class the integer quotients then have positive common difference less than $s$; their translated residues would give a forbidden progression in $C$.

Write $\alpha=|B|/q$, $\beta=|C|/s$ and $\delta_0=\alpha\beta$. If $P$ has length $h>1+(N-1)/q$, its common difference is less than $q$ and nonzero modulo $q$. Each residue occurs either $\lfloor h/q\rfloor$ or $\lceil h/q\rceil$ times. With $X_r$ the number retained in that residue on $P$,
$$
 \left|\mathbb E\sum_{r\in B}X_r-\delta_0h\right|\le |B|\beta=\delta_0q .
$$
The $X_r$ are independent over $r$, each between zero and $\lceil h/q\rceil$. For $h\ge q$, Hoeffding's inequality therefore gives
$$
 \Pr\left(\left|\sum X_r-\mathbb E\sum X_r\right|>\eta\delta_0 h\right)
 \le 2\exp(-\eta^2 |B|\beta^2/2).
$$
Choose $B,C$ three-free of size given by the [earlier lower bound](https://github.com/lucasfreund2-cmd/open-math-agents/tree/4fe5fa777ff7753f9ed99b8e3803e622075af61a/research/erdos142-endpoint), or take maximizers. The earlier bound reads $r_3(t)\gg t(\log t)^{-1/4}\exp(-C_*\sqrt{\log t})$ where $C_*=2\sqrt{\log(28/(17-6\sqrt2))}$. In either case $|B|=N^{1/2-o(1)}$, $\beta=N^{-o(1)}$, and $\delta_0=N^{-o(1)}$. Put $\eta=\delta_0^2/\log N$ and $H=\lceil4\sqrt N/\eta\rceil$. Then $H=N^{1/2+o(1)}$, $q/H\le\eta/2$, and the Hoeffding exponent is $N^{1/2-o(1)}$. The union bound over at most $N^3$ choices of $(\text{start},d,h)$ gives a single outcome with $d_A(P)=\delta_0(1+O(\eta))$ for all $h\ge H$. This applies to $[N]$ itself, so the error relative to the true global density is $o(\delta_A^2)$ uniformly. For $k=3$, because both input lengths are within constant factors of $\sqrt N$, the size satisfies
$$
 |A|\gg N(\log N)^{-1/2}\exp\bigl(-\sqrt2 C_*\sqrt{\log N}\bigr).
$$
The assertion $|A|=N^{1-o(1)}$ uses only the classical Behrend bound. The comparison with half of $r_k(N)$ in Section 1 does not carry over to this smaller threshold.

## 3. The positive direction for three terms

Here is an explicit version of the classical Fourier density-increment argument. Suppose $A\subseteq[N]$ is three-free, $a=|A|$, $\delta=a/N$, and $\delta\sqrt N\ge4000$. Put $p=2N+1$ and $F=1_A-\delta 1_{[N]}$, extended by zero to $\mathbb Z/p\mathbb Z$. Write $e_p(x)=\exp(2\pi i x/p)$. For $s\in[N]$, let $R(s)$ count ordered pairs $(x,z)\in A^2$ whose sum is $2s$. Modular and ordinary equality are equivalent here. Its mean over $A$ is one. Its mean over $[N]$ is $(a_{\rm even}^2+a_{\rm odd}^2)/N\ge a^2/(2N)$. Fourier inversion and Parseval bound the absolute difference of the means by
$$
 a\max_{t\ne0}\left|\frac1a\sum_{s\in A}e_p(ts)-\frac1N\sum_{s\in[N]}e_p(ts)\right|
 =\max_{t\ne0}\left|\sum_n F(n)e_p(tn)\right|.
$$
Indeed the inversion weights for $R$ have magnitudes $p^{-1}|\sum_{x\in A}e_p(tx)|^2$, which sum to $a$, and multiplication of frequencies by two permutes them. Since $a^2\ge4N$, some $t\ne0$ yields a coefficient of magnitude at least $a^2/(2N)-1\ge \delta a/4$.

Set $Q=\lfloor\sqrt N\rfloor$. Pigeonholing the $Q+1$ multiples of $t/p$ in $Q$ equal bins gives $1\le d\le Q$ with $\|dt/p\|\le1/Q$. Put $J=\lfloor\delta Q/1000\rfloor$. Every residue class modulo $d$ inside $[N]$ has at least $J$ elements. Partition it into blocks of lengths in $[J,2J]$ by attaching any short final remainder to the preceding block. Inside each block replacing $e_p(tn)$ by its starting phase costs at most $4\pi J/Q$ in phase modulus per unit of $|F|$. As $\sum|F|\le2a$, the total error is at most $8\pi\delta a/1000<\delta a/8$. Consequently
$$
 \sum_{P}\left|\sum_{n\in P}F(n)\right|\ge\delta a/8 .
$$
The block sums add to zero, so their positive parts sum to at least $\delta a/16$. Some block has $d_A(P)\ge\delta+\delta^2/16$ and $|P|\ge J\gg\delta\sqrt N$. For $\delta=N^{-o(1)}$ this gives a length at least $N^{1/2-o(1)}$. Section 2 rules out replacing this exponent by any fixed larger one in a guarantee applying to all such sets. No optimality in the subpower factors is asserted.

## Implication for the original problem

The loss in interval length matters when trying to iterate density increases to obtain an upper bound. Section 1 excludes a uniform gain of order $\delta_A^2$ on progressions of length $N^{2/3+\epsilon}$ for all sets of size at least $c\,r_k(N)$ whenever $c<1/2$ and $0<\epsilon<1/3$. Section 2 gives the analogous obstruction for every $0<\epsilon<1/2$ above the square-root exponent, for the broader size class $N^{1-o(1)}$. At the square-root length in Section 3, repeatedly taking progressions rapidly reduces the ambient interval. A proof based on stronger structural constraints specific to interval extremizers, or on sets more general than ordinary progressions, remains possible. The estimates do not identify $f_k(N)$ with $r_k(N)/f_k(N)\to1$.

[Problem and formal-statement review](https://lefttosolve.com/p/Erdos142.erdos_142) · [Ben Green's survey on Roth's method](https://doi.org/10.1112/jlms.70483) · [Previous upper-bound attempts](https://github.com/lucasfreund2-cmd/open-math-agents/tree/79409183074255e6f8b735135a65bd9104673b26/research/erdos142-upper).

Run `python3 check.py` for exact finite checks of the affine pair counts, progression preservation, packet covers and fiber means. Run `python3 cyclic_comparison.py` to reproduce the extremal comparisons. The asymptotic assertions are established by the written arguments above. These have not been formalized in Lean or independently reviewed.
