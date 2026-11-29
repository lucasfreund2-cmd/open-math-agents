# An endpoint lower bound for three-term progression-free sets

29 November 2026

Let $r_3(N)$ be the maximum size of a subset of $\{1,\ldots,N\}$ containing no three-term arithmetic progression of positive common difference. Write
$$
 E=\frac{17-6\sqrt2}{28},\qquad
 C_*=2\sqrt{\log(1/E)}=2.182116624879836\ldots .
$$
All logarithms are natural. The construction of CubeJerry [2] gives the eventual lower bound $N\exp(-C\sqrt{\log N})$ for each fixed $C>C_*$. We use the same profile, trim its moving angular boundaries, and keep different curvature bounds in the two coordinates. This gives a lower bound at $C_*$ with an explicit secondary factor.

**Theorem.** There are absolute constants $c>0$ and $N_0$ such that for $N\ge N_0$,
$$
 r_3(N)\ \ge\ c\,\frac{N}{(\log N)^{1/4}}
                \exp\!\bigl(-C_*\sqrt{\log N}\bigr).
$$
This is a written proof. It gives no upper estimate of the same size. The ratio-one asymptotic requested in Erdős #142 remains open.

### 1. The two-dimensional input

Use coordinates $(s,a)\in[0,1)\times[-1/2,1/2)$ on the torus $(\mathbb R/\mathbb Z)^2$. A modular progression satisfies $x+z=2y$ on this torus. In the signed six-width construction [2], the lower region $0<s<1/2$ has one angular interval and the upper region $1/2<s<1/2+h$ has two. Endpoints of all intervals are excluded. Sections at the two outer heights and at $s=1/2$ can be omitted. We use the following properties of its optimal ideal region $T$.

1. Its area is $E$. Inside each height region, all angular endpoints, with the two upper intervals individually labelled, are Lipschitz with constant at most one.
2. A modular progression inside $T$ has $2s_y=s_x+s_z$ or $2s_y=s_x+s_z-1$. The upward wrap $2s_y=s_x+s_z+1$ is excluded.
3. Define $u=a$ in the lower interval and in the negative upper interval, and $u=a-1/2$ in the positive upper interval. If three angular representatives satisfy the modular midpoint relation and belong, with their labels, to the angular section at a single height, then its section inequality is
$$
 4(u_x^2+u_z^2-2u_y^2)\ \ge\ (a_x-a_z)^2.                 
$$

Here are the formulas to specify the input and its provenance. Set
$$
 p=(15\sqrt2-4)/14,\quad q=(3\sqrt2+2)/7,\quad
 w=(5-3\sqrt2)/7,\quad h=(1-w)/(p+q).
$$
The lower section is $(-ps/2,\min(w+qs,1-ps)/2)$. At upper offset $t=s-1/2$ the intervals are
$$
 (1/4-V/4,1/4+P/4),\qquad (-1/4-M/4,-1/4+U/4),
$$
where
$$
\begin{aligned}
 U&=1-2pt, &P&=\min(U,2w+q-1+2qt),\\
 V&=\min(1-2w-2qt,1-w-q/2+(p-q)t), &M&=\min(V,p-1+2pt).
\end{aligned}
$$
The endpoint slopes have absolute value at most $\max(p/2,q/2,|p-q|/4)<1$, including across switches by continuity. Integration gives $E$ as in [2]. Its lower/lower and lower/upper section inequalities exclude the upward wrap pointwise, before any trimming. For the section inequality, a lower section has width at most $1/2$. For upper endpoints with the same label the folded midpoint equation is ordinary. For opposite labels the only permitted folded discrepancy is $u_x+u_z-2u_y=-1/2$; the opposite sign is excluded by $P+U+2\max(V,M)\le2$. With $b=(u_x+u_z)/2$ this gives $b<-1/4$ and
$$
 u_x^2+u_z^2-2u_y^2=(u_x-u_z)^2/2-b-1/8
 \ \ge\ (u_x-u_z)^2/2+1/8.
$$
Since $|a_x-a_z|\le|u_x-u_z|+1/2$, the section inequality follows by squaring. These section and area properties are the ingredients taken from [2].

### 2. A quantitative trim and its midpoint inequality

For $0<\varepsilon<1/10$, delete the height band $|s-1/2|\le\varepsilon$. Trim $\varepsilon$ from **each angular end** of every remaining interval, discarding intervals shorter than $2\varepsilon$. The resulting region $B$ has area $\rho\ge E-6\varepsilon$. Indeed the deleted band costs at most $2\varepsilon$, and at most two angular intervals per height cost at most $4\varepsilon$ more after integration.

Put $K=12/\varepsilon^2$ and $F(s,a)=Ks^2+4u^2$, so $0\le F\le K+1$. For every modular progression in $B$ we claim
$$
 F(x)+F(z)-2F(y)\ \ge\
        (K/4)(s_x-s_z)^2+(a_x-a_z)^2.                    
$$
If the height midpoint is ordinary and $|s_x-s_z|<\varepsilon$, the endpoints are in the same height region, because the interface band has been deleted. Their distance in height from $s_y$ is less than $\varepsilon$. Trimming and the Lipschitz bound place **both endpoints and the midpoint in the untrimmed angular section at $s_y$**, preserving their labels. The section inequality therefore applies. The height contribution is $K(s_x-s_z)^2/2$.

For an ordinary height midpoint with $|s_x-s_z|\ge\varepsilon$, reserve $K(s_x-s_z)^2/4$ for the right of the claimed inequality. The remaining height contribution is at least $K\varepsilon^2/4=3$. This pays both the possible angular loss $8u_y^2\le2$ and $(a_x-a_z)^2\le1$. For a downward wrap the height contribution is
$$
 K\bigl((s_x-s_z)^2/2+s_x+s_z-1/2\bigr).
$$
Here $s_x+s_z\ge1$, so the extra term alone is at least $K/2\ge3$. Property 2 excludes every other case. This proves the midpoint inequality.

### 3. Transfer to integers with an explicit prefactor

On $B^m$ use the sum of $m$ independent copies of $F$ under normalized area measure. Its variance is at most $m(K+1)^2/4$. Chebyshev's inequality puts at least $3/4$ of the mass in an interval of length $2(K+1)\sqrt m$. Partition this interval into pieces of length at most $d$. Some slice $S$ has Haar measure
$$
 |S|\ \ge\ c_0\rho^m\min\!\left(1,\frac{d}{(K+1)\sqrt m}\right)
$$
for an absolute $c_0>0$. For a midpoint triple in $S$, the sum of its potential gaps is at most $2d$. By the midpoint inequality the vector of endpoint differences in the fixed representatives belongs to the ellipsoid
$$
 \sum_{j=1}^m\bigl((K/4)\Delta s_j^2+\Delta a_j^2\bigr)\le 2d .
$$
Its volume is at most $(4\pi e d/(m\sqrt K))^m$, by the volume of the $2m$-ball and $m!\ge(m/e)^m$. Reduction modulo one can only decrease this volume. Set $d=m\sqrt K\,N^{-1/m}/(8\pi e)$. For a uniform direction $\theta$ on the torus of dimension $2m$, each $2t\theta$ is uniform. The union bound for $1\le t\le N$ is at most $2^{-m}<1$. Fix a direction avoiding the projected ellipsoid for all those $t$.

For a uniform translate $\xi$, the expected count of $n\in[1,N]$ with $\xi+n\theta\in S$ is $N|S|$. Some translate attains at least this count. Its selected integers cannot contain $n,n+t,n+2t$: the difference of the two endpoints would put $2t\theta$ in the forbidden projection.

Finally choose $\varepsilon=E/(12m)$, so $\rho^m\ge E^m(1-1/(2m))^m\ge E^m/2$. Now $K\asymp m^2$ and the slice estimate yields
$$
 r_3(N)\gg N\,m^{-1/2} E^m N^{-1/m}.
$$
For large $N$ take $m$ to be the nearest integer to $x=\sqrt{\log N/\log(1/E)}$. Writing $A=\log(1/E)$ gives the exact rounding identity
$$
 Am+\log N/m=2Ax+A(m-x)^2/m .
$$
The last term is bounded, and $m^{-1/2}\asymp(\log N)^{-1/4}$. This proves the theorem.

### 4. A limit on further extensions of two rational profiles

The separate computations here do not enter the lower-bound proof. For the two rational parameter choices below consider the three closed polygons of the six-width region truncated at $b=1/(2p)$. The triangle $H$ from [3] has vertices $(2b,1/2),(2b,w+qb),(2h,1-ph)$. Its open interior is disjoint from the modular sum of these three polygons. Direct integration of their periodic sum shows that the uncovered area is exactly $|H|$. Adding even one whole upper inverse sheet of $H$ makes the closed sumset the entire torus. This particular rule for adding a region whose double avoids all old endpoint sums therefore has no further positive-area candidate on the completed rational shapes.

For $(p,q,w)=(69/56,25/28,3/28)$, the original uncovered area is $3481/7931826$. For the closer rational approximation $(2416/1965,1121/1257,178159/1646670)$, it is
$$
 \frac{13440725049407881}{33574819758485775360}.
$$
In both cases the uncovered area after adding a single upper sheet is exactly zero.

The companion checker forms each pairwise Minkowski sum, clips all relevant integer translates to the unit square, and partitions the square at polygon vertices and edge crossings. Within each vertical slab the union length is affine, so its midpoint integrates it exactly. A finite union of closed polygons is closed; a nonempty open complement in the torus has positive area. Boundaries may differ for open representatives. Run `python3 check_cover.py` to reproduce both calculations. This obstruction concerns the stated geometric extension, and leaves open constructions that change the block or its midpoint rule.

### Sources and verification

1. Elsholtz, Hunter, Proske and Sauermann, *Improving Behrend's construction: Sets without arithmetic progressions in integers and over finite fields*. [arXiv:2406.12290](https://arxiv.org/abs/2406.12290).
2. CubeJerry, *Signed six-width profiles and an exact optimized area*, §§1–6. Source for the profile, its area and its section inequalities. [Pinned research note](https://github.com/CubeJerry/open-math-agents/blob/50e0981c35948e12cbb9f77a06b22bf19d5eb27f/research/erdos142-20261128/round2/signed-six-width-continuation.md).
3. Deldor14, *Una minorazione per $r_3(N)$ dai due fogli superiori del toro*. Source for the rational two-sheet construction. [Pinned research note](https://github.com/Deldor14/open-math-agents/blob/d5e70688f6b255f5b4a8c2560ba0198bd2c08f54/research/erdos142-parity/DueFogli.txt).
4. [Original Erdős problem](https://www.erdosproblems.com/latex/142) and [LeftToSolve statement review](https://lefttosolve.com/p/Erdos142.erdos_142).

The proof is a research note without a Lean certificate or external review. The companion `audit_endpoint.py` uses SymPy to check the integrated area, endpoint slopes and folded-square identity.