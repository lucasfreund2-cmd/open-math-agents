# Two upper-bound approaches to Erdős #142

29 November 2026

The objective is an independent asymptotic equivalent for the unrestricted maximum $r_k(N)$, for every fixed $k\ge3$. This note records what two attempts to obtain its missing upper bound actually prove. The full problem remains open.

## 1. Keeping only selected common differences

Let $r_{k,D}(N)$ be the maximum size of a subset of $[N]=\{1,\ldots,N\}$ avoiding nonconstant $k$-term progressions whose positive common difference lies in a prescribed set $D$ of $m\ge1$ positive integers. For every $k\ge3$,
$$
 r_{k,D}(N)\ \ge\ \frac{N}{4m}r_k(m).
$$
In fact, the same construction retains at least the fraction $r_k(m)/(4m)$ of any nonnegative weights on $[N]$.

**Proof.** Use a circle of circumference $2m$. For uniform $\theta$ on this circle, the event that $d\theta$ has distance less than $1/2$ from zero has probability $1/(2m)$ for each $d\in D$. Fix a $\theta$ avoiding the union, which has measure at most $1/2$. Center open intervals of length $1/2$ at the elements of an optimal $k$-free set in $[m]$. Retain $n$ when $n\theta+\xi$ lies in this union. Averaging the shift $\xi$ proves the weight bound.

Suppose a retained progression has step $d\in D$. Its successive circle images have representatives $a_i+e_i$ with $a_i$ among the chosen integer centers and $|e_i|<1/4$. Every consecutive second difference of these representatives is a multiple of $2m$. The center second difference is an integer, while the error second difference has absolute value strictly below one. Hence the integer center second difference is a multiple of $2m$, and its absolute value is at most $2m-2$. It is zero. Thus the centers form an ordinary integer progression. They must all be equal by $k$-freeness. Two successive images in one open interval have distance less than $1/2$, contrary to the choice of $\theta$.

For $D=[m]$ and $m\mid N$, partitioning $[N]$ into length-$m$ blocks gives the reverse bound $r_{k,D}(N)\le N r_k(m)/m$. Thus the worst possible list of $m$ steps is understood up to a factor of four in this comparison. It leaves $r_k(m)$ itself to be estimated.

**Consequence for the previous three-term lower bound.** Write $L(N)=N(\log N)^{-1/4}\exp(-C_*\sqrt{\log N})$, where $C_*=2\sqrt{\log(28/(17-6\sqrt2))}$. The [preceding written proof](https://github.com/lucasfreund2-cmd/open-math-agents/tree/4fe5fa777ff7753f9ed99b8e3803e622075af61a/research/erdos142-endpoint) gives $r_3(N)\gg L(N)$. If an upper proof using **only the prohibitions for $D$** is to give $r_{3,D}(N)\le K L(N)$ with fixed $K$, it requires
$$
 m\ \ge\ N\exp(-O_K(\sqrt{\log N})).
$$
Indeed, for $m\le N$ the ratio of the transferred lower bound to $L(N)$ is bounded below by a constant times $(\log N/\log m)^{1/4}\exp(C_*(\sqrt{\log N}-\sqrt{\log m}))$ for large $m$. Bounded $m$ is immediately excluded. This is a necessary condition for this proposed upper-bound scale. Whether $L(N)$ gives the correct order for $r_3(N)$ is unknown.

## 2. Using all differences through selected points

Call $S\subseteq[N]$ a seed. It is $k$-free. An admissible extension $A\supseteq S$ has no nontrivial $k$-term progression meeting $S$. Progressions wholly in $A\setminus S$ are allowed. For $k=3$ write $H_t(N)$ for the minimum, over all $t$-point three-free seeds, of the largest admissible extension size. The minimum gives the most restrictive possible choice of seed.

**Theorem.** Uniformly for $1\le t=o(\log N)$, $H_t(N)=(1/2+o(1))N$. For $\log N\ll t=o(N^{1/3})$ (here $t/\log N\to\infty$), $H_t(N)=o(N)$. More precisely, given any fixed $0<\alpha<1/2$, the smallest three-free seed whose anchored constraints force $|A|\le\alpha N$ has size $\Theta_\alpha(\log N)$. The lower-bound construction works for **every fixed $k\ge3$** and every $k$-free seed of the stated size.

### Few anchors leave almost half the interval available

Take a prime $p\le N$ with $p/N\to1$ as $N\to\infty$; the prime number theorem suffices. Fix $s_0\in S$. For $t\ge2$, let $Q=\lfloor(p-1)^{1/(t-1)}\rfloor$. There exists $0<a<p$ for which all $(s-s_0)a/p$ are within $1/Q$ of zero modulo one. Indeed the $p$ vectors with coordinates $j(s-s_0)/p$ modulo one, for $s\ne s_0$, fall in $Q^{t-1}<p$ equal boxes. Subtract two vectors in the same box. For $t=1$ use $Q=p$ and $a=1$. The map $x\mapsto (x-s_0)a/p$ sends $[p]$ bijectively onto the equally spaced $p$-grid and preserves progressions modulo one.

For odd $J$, let $b_0(x),\ldots,b_{J-1}(x)$ be the first $J$ binary digits of $x$ on the unit circle, and put
$$
 h_J(x)=\sum_{j=0}^{J-1}(-1)^j(2b_j(x)-1).
$$
Away from dyadic endpoints, $h_J(-x)=-h_J(x)$ and $|h_J(2x)+h_J(x)|\le2$ by shifting the binary expansion. Thus $h_J(x)\ge3$ prevents both $-x$ and $2x$ from having score at least three. Under Lebesgue measure the signed digits are independent fair signs. The fraction with score at least three is exactly $1/2-2^{-J}\binom{J}{(J+1)/2}$, hence at least $1/2-O(J^{-1/2})$.

From these cells delete the $3/Q$-neighborhoods of every multiple of $2^{-J}$. Call the remainder $B$. Its density on the $p$-grid is at least
$$
 \frac12-O\left(J^{-1/2}+2^J/Q+2^J/p\right).
$$
The final error is the grid discrepancy for at most $2^J$ intervals. Choose $J$ to be the largest odd integer at most $(\log_2 Q)/2$. For $t=o(\log p)$, $Q\to\infty$, so the error vanishes. Quantitatively it is $O(\sqrt{t/\log p})$ when $(\log p)/t$ is sufficiently large. All nonzero points of the odd $p$-grid and their doubles are nondyadic.

Take the preimage of $B$ in $[p]$ as the bulk and add $S$. No mixed three-term progression is possible:

- With an anchor in the middle, one bulk endpoint would be within $2/Q$ of the negative of the other. The former is more than $3/Q$ from a dyadic boundary; the required high score contradicts the reflection identity.
- With an anchor as an endpoint and two bulk points, the other endpoint would be within $1/Q$ of twice the bulk midpoint. The doubling identity gives the same contradiction.
- With two anchors, a bulk endpoint would lie within $3/Q$ of zero. A bulk midpoint would lie within $1/Q$ of zero or $1/2$. These neighborhoods were deleted.

Every mixed $k$-term progression, $k\ge3$, contains three consecutive terms involving both types of points. A progression wholly within the seed is excluded by hypothesis. This gives an anchored extension of size at least $(1/2-o(1))N$.

For the matching upper bound on $H_t(N)$ when $k=3$, put an anchor at a middle point of $[N]$. The pairs reflected about it contribute at most one element apiece. At most one additional point is unpaired, so every extension has size at most $N/2+1$. The seed can be grown greedily to $t=o(\log N)$ while remaining three-free, since each pair of existing points forbids at most three possible additions.

### Fourier-uniform anchors give a conditional upper bound

Take the odd modulus $p=2N+1$. For nonempty $S\subseteq [N]$, let $\gamma$ be the maximum, over the nonzero frequencies modulo $p$, of the absolute difference of the two complex means, namely
$$
 \gamma=\max_{\xi\ne0}\left|
 |S|^{-1}\sum_{s\in S}e^{2\pi i\xi s/p}
 -N^{-1}\sum_{n=1}^N e^{2\pi i\xi n/p}\right|.
$$
For every $A\supseteq S$ with no nontrivial triple **centered** in $S$,
$$
 |A|\le N\gamma+\sqrt{N^2\gamma^2+2N}.
$$
To see this, write $R(s)=\#\{(x,z)\in A^2:x+z=2s\}$. Its mean over $S$ equals one. Its mean over $[N]$ equals $(|A_{\rm even}|^2+|A_{\rm odd}|^2)/N\ge |A|^2/(2N)$. By Fourier inversion the absolute difference of these means is at most $\gamma p^{-1}\sum_\xi|\sum_{x\in A}e^{2\pi i\xi x/p}|^2=\gamma |A|$. Here $p>2N$ prevents wraparound, and multiplication of frequencies by two is a permutation. Solving the quadratic proves the bound.

For independent uniform samples of size $t$, applying Hoeffding to the real and imaginary parts and taking a union bound over frequencies gives $\gamma\le C\sqrt{(\log N)/t}$ with probability tending to one for a sufficiently large absolute $C$. The probabilities of a repeated point and a nontrivial internal progression are $O(t^2/N)$ and $O(t^3/N)$, respectively. Thus an actual $t$-point three-free seed with this discrepancy exists for $t=o(N^{1/3})$. This proves the large-$t$ bound on $H_t$. For fixed $\alpha$, taking $t=C_\alpha\log N$ with sufficiently large $C_\alpha$ gives the upper direction of the threshold. The explicit lower-construction error, with sufficiently small $t/\log N$, gives the lower direction.

## The unproved step for the original problem

The Fourier certificate bounds sets **containing the chosen seed**. An arbitrary maximum progression-free set need not contain it. For a concrete demonstration, on $[22]$ the three-free seed $\{4,6,7,11,13\}$ has largest anchored extension of size six, while $r_3(22)=9$. The companion checker computes both maxima by branching on every possible point deletion from a forbidden triple; it also checks the ten individual common differences at $N=22$ and the binary-cell construction for six odd lengths.

For an upper bound of order $L(N)$, the Fourier estimate would suffice with $\gamma=O(L(N)/N)$. Suitable specially chosen seeds exist even at that error, by taking $t$ of order $(\log N)(N/L(N))^2=N^{o(1)}$. The needed uniform statement for possible extremizers, or a density increment which replaces that statement and closes after all losses, has not been proved. There is also an explicit obstruction to a uniform choice of seed on the original interval. Put $M=\lfloor N/10\rfloor$ and take any nonempty $S\subseteq[M]$. For the frequency $2$ modulo $p=2N+1$, all the phases from $S$ lie in an arc of angle at most $2\pi/10$, so the absolute value of their mean is at least $\cos(\pi/10)$. The mean for $[N]$ has modulus $\sin(\pi/p)/(N\sin(2\pi/p))=1/(2N\cos(\pi/p))$. Thus every such seed has $\gamma\ge\cos(\pi/10)-O(1/N)$. The smaller interval already contains three-free sets of size at least a constant times $L(N)$ by the preceding lower bound. Any attempt to cover all relevant sets by these Fourier certificates must account for localization. This example does not assert that the smaller interval contains a global maximizer.

Neither theorem identifies an asymptotic equivalent for $r_k(N)$.

[Original question](https://www.erdosproblems.com/142) · [LeftToSolve statement review](https://lefttosolve.com/p/Erdos142.erdos_142) · [Bloom and Sisask's unconditional three-term upper bound](https://arxiv.org/abs/2309.02353).
