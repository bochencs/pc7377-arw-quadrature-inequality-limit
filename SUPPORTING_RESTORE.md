# Active addition, restoration with Poisson input, and the general finite-measure limit

This self-contained supplement accompanies **PC-7377** (`PROOF.md`).
Throughout, **Q** denotes `PROOF.md` (*Interior local equilibrium and quadrature
for activated random walk*). **L** denotes the superseded earlier
`SUPPORTING_LOCAL.md` from the initial revision; the proofs below replace it
completely and do not depend on L.

The finite algebra in §§1–3 is the argument of issue 9698, PC-13977,
restated here. The increasing weight on a kill count and its joint
comparison with Poisson addition are proved in §§3–4. Section 4 gives
Q (7) and a version allowing arbitrarily many initial particles at the
target without a case split.

| Earlier reference | Replacement in this supplement |
|---|---|
| L, “PROOF (3), (4)” | (R3), (R4) in §2, with the marked variables from §1 |
| L, “PROOF §3” and “PROOF (8)” | (R6) in §3 and the first identity of (R8) in §4 |
| L (2)–(4), also cited as “Supporting Local Comparison §1” in Q | (R7)–(R9), followed by (R10) for Q (7) |
| L, “PROOF §§3–5”, and Q §§3–4, finite comparisons | §§3–5 below, including continuity and passage to full space |
| L, “LIMITS §§1, 2, 4”, and Q, wired limits and mixing | §§5–6 below |
| L, “INNER (1)”, as used for local convergence | Q (4)–(6), with the point source and the ball described in §5 below |
| Q §6, “general-input extension” | §7 below |

No estimate for the radius of the visited set enters these steps.
Identifying a density from the **number of visited sites** is a separate
argument. In particular, weak convergence of the sleeper measures alone
does not prove an outer radius bound. For the separate shape argument,
[Supporting Point-Source Density Identification](SUPPORTING_DENSITY.md) (D1) follows from Q (1)–(3) and §§1–5 below
without any shape input. Its (D4) and (D3) supply the inner and outer
estimates cited in L §3 and Q §5. Its (D5) then identifies the
point-source aggregate density in every dimension.

## 1. Finite stabilization and marked trajectories

Let \(V\) be a finite graph. On jumping at \(i\) choose \(j\in V\) with
probability \(P_{ij}\), and the sink with the remaining probability.
Options may have distinct labels, even at the same destination.
Every site must have a positive-probability path to the sink.
The independent instructions at \(i\) are sleep with probability
\(s_i=\lambda_i/(1+\lambda_i)\) and jump with probability \(q_i=1-s_i\),
with \(0<\lambda_i<\infty\). Write \(t_i=q_i/s_i\).
A sleep acts on a lone active particle and does nothing to a group.
An arrival wakes a sleeper. A legal step uses the next instruction at
a site with at least one active particle. These are the jump and sleep
probabilities for the continuous-time model. At a multiply occupied site
ineffective sleep attempts can be skipped until the next jump.

Order local states by \(0<\mathrm{sleep}<1<2<\cdots\).
An arrival after a legal local instruction can be moved before it,
preserving legality and the local outcome. For the sleep instruction
this uses immediate waking. A self-loop is a departure and immediate arrival.
Each local operation is increasing on its legal domain. Thus, to compare two
runs on the same stacks, advance all arrivals at a site to its beginning
in the local computation. A legal run cannot first exceed the counts of
a legal stabilization at a site. At that instant it has used the same
local instructions and has received at most as many arrivals there,
so the site must be stable. This proves uniqueness of the instruction
counts, the terminal state and every labeled exit count.

For a fixed total particle bound the stabilization length has a geometric
tail in blocks of bounded length. Prescribe distance-decreasing jumps to the
sink at successive active sites. The sum of distances to the sink over all
particles decreases at every prescribed step. The probability of the prescribed
choices is bounded below by a positive constant for a whole block.
This bound is uniform in a neighborhood of a fixed parameter whenever
its finitely many exit paths keep positive probability there.
Conditional on a finite history obtained by reading only needed instructions,
the unused suffixes remain independent fresh stacks. This follows by
conditioning separately on each such history. Advancing extra active
inputs to the start preserves legality of a previous run. Processing
the extra inputs afterward gives the stabilization with all inputs
present initially. In particular active additions commute, including
multiplicative weights for labeled exits.

Mark a chosen class of sink exits and assign a weight \(y\in[0,1]\)
per marked exit. Other sink exits have weight one. Let \(c_i(y)\)
be the sum of the weighted sink probabilities conditional on a jump
at \(i\). On \(W\subset V\) retain these same weights, but give weight
zero to transitions into \(V\setminus W\). Thus trajectories entering
a forbidden vertex are discarded.

Vectors on \(W\) have basis \(e_S\) for sleeper sets \(S\subseteq W\).
Write \(x_i\) for the weighted active-addition operator on this space.
Define
\[
 m_i=c_i(y)I+\sum_{\ell\in W}P_{i\ell}x_\ell,\qquad
 z_i=(1+t_i)x_i-t_i m_i .
\]
Adding twice at \(i\) forces a jump before either added particle can sleep.
If \(i\) is vacant, separate the first instruction after a single addition.
This gives
\[
 x_i(x_i-m_i)=0,\qquad
 z_i e_S=e_{S\cup\{i\}}\quad(i\notin S).                              \tag{R1}
\]
For the first identity, after the jump the residual input consists of one
addition at \(i\) and the jump destination, with any original sleeper at
\(i\) awake as in a single addition.

The commutative polynomial algebra in the \(x_i\) modulo the first
relations in (R1) identifies with the vector space via action on
\(e_\varnothing\). Indeed put \(x_B=\prod_{i\in B}x_i\).
For \(i\in B\), \(x_Bx_i=x_Bm_i\). Solving these linear equations
for \(i\in B\) uses the inverse of \(I-P_{BB}\), which exists by
absorption. Thus multiplication by any generator keeps the square-free
span invariant. Its dimension is at most \(2^{|W|}\). The square-free
products of the \(z_i\) give every basis vector by (R1), proving the
identification.

## 2. Removal of a site and the positive cone

Write \(W-j=W\setminus\{j\}\).
Substitute \(x_j=0\) and keep the other active variables to obtain the
map \(D_j^W\) into the algebra on \(W-j\). Relation (R1) gives exactly
the smaller relations. On a monomial of **active** inputs this discards
precisely those trajectories which visit \(j\), including initial visits.
In particular the remaining vector has nonnegative polynomial coefficients
in \(y\). The substitutions commute,
\[
               D_j^{W-k}D_k^W=D_k^{W-j}D_j^W \quad(j\ne k).          \tag{R2}
\]
Let \(\Pi_{j0}^W,\Pi_{j1}^W\) select configurations with \(j\) vacant
or occupied, respectively, then erase \(j\). Write \(E_j^W\) for
extension by a vacancy. Substitution in the \(z_i\) basis gives
\[
 \begin{split}
 M_j^W&=c_j(y)I+\sum_{\ell\in W-j}P_{j\ell}x_\ell^{W-j},\\
 D_j^W&=\Pi_{j0}^W-t_j M_j^W\Pi_{j1}^W,\qquad
 A_j^W=I-E_j^W D_j^W .
 \end{split}                                                        \tag{R3}
\]
Indeed \(z_j\) becomes \(-t_j M_j^W\) and each other \(z_i\) becomes
the smaller stable variable. Thus \(D_j^WE_j^W=I\).
The operator \(A_j^W\) vanishes on vacant components at \(j\).
On occupied ones it retains the vector and adds the nonnegative term
\(t_jE_j^WM_j^W\Pi_{j1}^W\).

We use the cone
\[
 {\cal C}_W=\{p\ge0:\ D_j^W p\ge0\text{ for every }j\in W\}.           \tag{R4}
\]
All these inequalities are coordinatewise. For \(j\ne k\) the operator
\(B_{jk}=M_j^W E_k^{W-j}-E_k^{W-j}M_j^{W-k}\) is nonnegative.
The first term starts with \(k\) vacant, jumps from \(j\) and stabilizes
forbidding \(j\). The second retains just the paths also avoiding \(k\).
By (R3),
\(D_j^W E_k^W=E_k^{W-j}D_j^{W-k}-t_jB_{jk}\Pi_{j1}^{W-k}\).
Substituting into \(D_j^WA_k^W\) and using (R2) gives
\[
 D_j^W A_k^W=A_k^{W-j}D_j^W+
                   t_j B_{jk}\Pi_{j1}^{W-k} D_k^W .                \tag{R5}
\]
Both terms are nonnegative on the cone. Since \(D_k^W A_k^W=0\),
every \(A_k^W\) preserves the cone. There \(0\le A_k^Wp\le p\) by (R3).

## 3. Addition and increasing weights on kills

First work with \(W=V,\ y=1\). Omit domain superscripts.
The kernel of \(D_i\) is the ideal generated by \(x_i\), because imposing
\(x_i=0\) presents exactly the smaller algebra. Thus \((x_i-m_i)A_i=0\).
The operator \(T_i=q_i I+s_i A_i\) preserves the cone and \(0\le T_ip\le p\)
on it. Decompose \(p=E_iD_i p+A_i p\) and use \(x_i=s_i z_i+q_i m_i\)
on the first part and \(x_i=m_i\) on the second. This gives
\[
 (x_i-I)p=s_i(z_i-I)E_iD_i p
                  +\sum_{\ell\in V}P_{i\ell}(x_\ell-I)T_i p.         \tag{R6}
\]
For \(p\in{\cal C}_V\) the first term pairs nonnegatively with every
increasing test on sleeper sets. This follows by (R1), since \(E_iD_i p\)
is nonnegative and supported on vacancies at \(i\). Iterate the second
term. At depth \(k\) all vectors inside the differences are in the cone
and bounded above by \(p\). The sum of the remaining \(\ell^1\) norms
is bounded by \(2\|p\|_1\Pr_i(\text{walk survives }k\text{ jumps})\to0\).
Therefore adding at \(i\) increases the law in stochastic order for
every \(p\in{\cal C}_V\). This includes any stabilized all-active input
by the no-visit interpretation of \(D_j\). Repeating the assertion uses
the new all-active input each time. No order assertion for an arbitrary
initial population of sleepers is needed.

Now let \(N\) count designated kills and \(S\) be the final sleeper set.
With fixed finite active input use \(p(y)=E[y^N e_S]=\sum_m p_m y^m\),
\(M_j(y)=\sum_l M_{j,l}y^l\), and
\(D_j(y)p(y)=\sum_k r_{j,k} y^k\).
All the coefficients displayed here are nonnegative by their trajectory
interpretations. They vanish above finite degrees because a kill consumes
a particle. For any nonnegative nondecreasing function \(b\) on the
nonnegative integers, coefficient comparison in (R3) gives
\[
 D_j(1)\sum_m b(m)p_m
 =\sum_k b(k)r_{j,k}
 +t_j\sum_{l,m}\big[b(l+m)-b(m)\big]M_{j,l}\Pi_{j1}p_m\ \ge0.        \tag{R7}
\]
Consequently \(E[b(N)e_S]\in{\cal C}_V\) at \(y=1\).
Mixtures of active inputs preserve this conclusion whenever the weight
is integrable. One can also count kills of proposed initial particles
rejected before stabilization. Condition on the initial choices and
replace \(b(m)\) by \(b(m+r)\) for \(r\) initial rejections.

## 4. Restoration, Poisson addition and Q (7)

In a finite graph satisfying §1 choose a collection of directed jump
options with the **same** original destination \(w\). Each time one is
chosen, let it succeed with probability \(\theta\), and otherwise kill
the particle. Use independent decisions at every occurrence. Ordinary
sink exits remain unchanged. Start with a fixed list of active particles
and add an independent \(\operatorname{Poisson}(t)\) number at \(w\).
Write \(F(\theta,t)\) for the resulting terminal law and \(N\) for the
number of designated kills. An optional variant subjects some fixed
original particles at \(w\) to the same independent success test initially,
counting each rejection as a designated kill. The Poisson additions are
always admitted.

Let \(x_w\) denote ordinary addition at \(w\) in the graph at parameter
\(\theta\), without an initial admission test. For \(0<\theta<1\),
\[
 \partial_\theta F=\frac{1}{1-\theta}(x_w-I)E_{\theta,t}[N e_S],
      \qquad \partial_t F=(x_w-I)F .                                \tag{R8}
\]
The \(t\)-derivative is from the right at zero. To prove the first
identity, fix the extra count and choose a deterministic legal rule.
Differentiate the probability of each trajectory, selecting one
Bernoulli decision at a time. This is legitimate on compact subintervals
of \(0<\theta<1\): absolute derivatives are bounded by a constant times
the probability times the number of decisions. The geometric tail in
§1 is locally uniform. For any history just before the chosen decision,
the two continuations differ by one active particle at \(w\). If some
initial decisions are still pending, first average over their common
remaining choices. By abelianness and fresh suffixes, the successful
continuation has the law \(x_w\) applied to the failed continuation.
The contribution from this history is the difference of those two laws
times the probability of reaching the decision. Multiplying by
\(1-\theta\) restores the probability of failing there. Summing counts
each actual kill once. This argument includes decisions on repeated
uses of a jump option and the optional initial decisions.

With \(q\) original and \(k\) extra particles, the norm of this derivative
is at most \(2(q+k)/(1-\theta)\). Thus averaging and differentiating the
Poisson series are justified locally uniformly with bounded \(t\).
Differentiation of its weights gives the second identity, since adding
one more Poisson particle deterministically is \(x_w\) on the terminal
law. At fixed \(t\) restoration increases all increasing expectations,
by (R6)–(R8) with \(b(m)=m\). This includes either endpoint by continuity.
Indeed with finitely many particles use finite-step approximation and
the exit paths available at that endpoint. At \(\theta=0\) every path
using a designated option can end early by killing. At \(\theta=1\)
the original graph has reachable sinks. Then average over the Poisson
count by bounded convergence.

Fix \(0<\theta_0<\theta_1<1,\ T>0\), set \(a=T/(\theta_1-\theta_0)\)
and \(t(\theta)=a(\theta_1-\theta)\). For any increasing \(0\le H\le1\),
\[
 E_{\theta_1,0}H\ \ge\ E_{\theta_0,T}H
        -T\sup_{\theta_0\le\theta\le\theta_1}
                   \Pr_{\theta,t(\theta)}\{N<a\}.                  \tag{R9}
\]
Indeed the derivative of the law along the segment is
\[
 (x_w-I) E_{\theta,t(\theta)}
             \left[\left(\frac{N}{1-\theta}-a\right)e_S\right].
\]
The positive part of the scalar weight is nondecreasing in \(N\).
By (R7) and (R6) its contribution is nonnegative against \(H\).
The negative part has magnitude at most \(a\mathbf1_{\{N<a\}}\).
A single addition changes an expectation of a test valued in \([0,1]\)
by at most one in absolute value. Integration proves (R9).

Now designate **all** options into \(w\). Keep \(w\) unprocessed and
stabilize the other sites, collecting arrivals there. For deterministic
active input \(\xi\), let \(K'\) be the number of arrivals and
\(K=K'+\xi(w)\). Give the \(K'\) incoming instructions fresh independent
uniform marks, unseen by this stopped experiment. Replay the same
outside run under \((\theta,t(\theta))\), still deferring every particle
at \(w\). All off-target steps are legal with exactly their old local
states, regardless of the marks, initial particles or Poisson count at
\(w\). Every incoming mark greater than \(\theta_1\) causes a kill
for any \(\theta\le\theta_1\). Complete the stabilization in legal order.
Conditionally on \(K'\), the number of these guaranteed kills has law
\(\operatorname{Bin}(K',1-\theta_1)\). It is at most \(N\).
No conditional independence of the final sleeper set is asserted.

Restoring from \(\theta_1\) to one at \(t=0\), then applying (R9), gives
the precise inequality Q (7),
\[
 \boxed{\displaystyle E_{1,0}H\ \ge\
 E_{\theta_0,T}H-
 T\Pr\{\operatorname{Bin}(K',1-\theta_1)<T/(\theta_1-\theta_0)\}.}    \tag{R10}
\]
The probability is averaged over the stopped experiment. In the variant
with admission tests for **all** \(\xi(w)\) original target particles,
(R10) holds with \(K\) in place of \(K'\) and the variant expectation
on the right. Simply include the fresh marks of the original target
particles in the guaranteed kills. The left side is unchanged.
In either case one may further delete the entire original input on
the right by conditioning on admissions and the Poisson count and
applying §3. This gives the same lower comparison law in both versions.

## 5. Stationary law, point drive and the use of collection

Return to nearest-neighbor simple symmetric walk on \(\mathbb Z^d\),
\(d\ge1\), with a fixed \(0<\lambda<\infty\), and kill upon leaving a
finite domain \(V\). Extend sleeper sets by vacancies. All comparisons
below concern stochastic order of the terminal laws.

**Stationarity.** Put \(\pi_V=x_V e_\varnothing\), using \(y=1\).
It is invariant under each active addition. In fact \(x_i x_V=m_i x_V\)
for \(i\in V\), and invertibility of \(I-P\) gives \(x_i x_V=x_V\).
If each drive site has positive probability this is the unique stationary
law. From any configuration one can wake a sleeper by driving at it,
then prescribe jumps along paths to the sink until all active particles
are gone. Repetition clears the graph with positive probability.
From empty, drive at any specified sites and prescribe immediate sleeps.
This proves irreducibility. Every finite all-active terminal law is
dominated by \(\pi_V\), since adding one active at each site gives
exactly that law by commutation.

**Domain comparison.** Embed a smaller domain in a larger one, first
killing every jump from the old domain into the extra sites. With no
extra input the old law is unchanged. Add any required extra active
particles and restore the killed options one at a time by §4.
Every intermediate graph has reachable sinks. Additional kills only
shorten an original exit path. This proves the domain comparison for
arbitrary finite active inputs and for \(\pi_V\). It also works with
fixed additional killing probabilities, including the partially
restored incoming options at \(w\) used in (R10).

Consequently \(\pi_V\) has a common limit \(\nu\) on all finite windows
along any increasing exhaustion. Indeed all-occupied probabilities for
finite subsets increase to their suprema by cofinality. Inclusion-exclusion
gives every pattern and consistency gives the law. It is translation
invariant. Write \(\rho=\nu(\eta_0=1)\), where \(\eta_i\) is sleeper
occupancy. In particular \(\rho\ge s=\lambda/(1+\lambda)>0\) by a
single-site comparison.

**Ordered couplings and mixing.** On a finite partial order a stochastically
larger law admits an ordered coupling with the smaller one. Connect two
copies of the state space according to the order, with source and sink
capacities given by the two probabilities. The upward-closure inequalities
give a unit flow by max-flow min-cut. On the countable lattice, extend
couplings of finite restrictions by conditional sampling and pass to a
weakly converging subsequence in the compact product space. Order then
holds simultaneously at all sites.

For disjoint finite sets \(V_i\), the product of the \(\pi_{V_i}\) is
dominated by \(\nu\). Start with independent disjoint blocks by killing
every interblock jump and apply the preceding comparisons. On windows
\(W_i\subseteq V_i\), both \(\nu\) and the product of its separate
window marginals dominate that same restricted product law.
The probability of any discrepancy under either ordered coupling is at
most the sum of the one-site deficits. Hence
\[
 \left\|\nu_{\cup W_i}-\bigotimes_i\nu_{W_i}\right\|_{\rm TV}
 \le 2\sum_i\sum_{v\in W_i}
                       [\rho-\pi_{V_i}(\eta_v=1)].                 \tag{R11}
\]
Taking separated translates of fixed windows and disjoint surrounding
boxes whose margins tend to infinity proves the mixing needed in Q.
For the one-site deficits use
\(\pi_{Q_m}(\eta_0=1)\le\pi_{V_i}(\eta_v=1)\le\rho\)
when \(v+Q_m\subseteq V_i\), where \(Q_m=[-m,m]^d\cap\mathbb Z^d\).
In particular the mean sleeper fraction under \(\pi_{Q_m}\) tends to
\(\rho\), by neglecting a fixed-width boundary layer and then increasing
the width. The fraction converges in \(L^2\) as well, by the coupling
with \(\nu\) and the variance estimate below.

**Full space.** With \(k\) particles there is a legal algorithm with a
uniformly positive probability of finishing within \(k^2+k\) instructions
from any possible state. From a multiply occupied site prescribe a jump
in direction \(e_1\), continuing at the arrival site if it was occupied.
Within \(k\) steps a vacancy is reached. The number of occupied sites
has increased. Repeat until only singletons remain, then prescribe
sleep for all active ones. Repeated trials give almost sure termination.
In continuous time each prescribed active site has probability at least
\(1/[k(1+\lambda)]\) of acting next, so the same conclusion holds.
The empty input needs no steps. The finite least-action argument of §1
applies to the union of the sites in any two finite runs. Thus with
common stacks the killed stabilizations in increasing cubes eventually
give the full-space result, because a finite stabilizing history fits
inside some cube. The active additions and domain comparisons pass to
the limit, all full-space terminal laws from finite all-active inputs
are dominated by \(\nu\), and total particle number is conserved.

**Point drive on a fixed cube.** Iterating \(x_w\) from empty on \(w+Q_m\)
gives a law tending to \(\pi_{w+Q_m}\). To see this, maintain a mixture
of square-free products \(x_B e_\varnothing\), initially \(B=\varnothing\).
On multiplication by \(x_w\), route an auxiliary walk from \(w\)
until it exits \(B\). At a site \(i\in B\) replace \(x_i x_B\)
by \(m_i x_B\), which justifies each step. On reaching a vacant site
of the cube insert it into \(B\), and at the sink leave \(B\) unchanged.
Transience justifies this expansion by truncating the walk and taking
the limit. Each proper \(B\) has positive probability of growth by
connectivity, with a common lower bound over finitely many \(B\).
Thus the mixture reaches the full cube almost surely. This proves the
claim, also for a Poisson drive count of mean tending to infinity.
Restricting full-space point drives to fixed cubes gives a lower bound,
and \(\nu\) gives an upper bound. Letting the number of particles tend
to infinity and then \(m\to\infty\) identifies the full-space point-source
window limit with \(\nu\).

**Collection at a moving target.** Suppose the domains contain \(w+Q_m\)
eventually for every fixed \(m\), and \(K\to\infty\) in probability.
For fixed \(0<\theta_0<\theta_1<1\) and \(T>0\) the error in the variant
of (R10) tends to zero. Indeed for a fixed success probability and fixed
threshold the binomial lower-tail probability tends to zero with its
number of trials. Bound the error first on \(K\ge k\), then send \(k\)
to infinity. Delete the original input on the right and kill on exit
from \(w+Q_m\), keeping the incoming options to \(w\) partially restored
there. The resulting lower bound on every increasing test of a window
in \(w+Q_m\) depends only on \(m,\theta_0,T\) after translation.
Take the input limit, then \(\theta_0\uparrow1\) with
\(\theta_1=(1+\theta_0)/2\). Fixed-graph continuity in §4 gives the
fully restored cube. Send \(T\to\infty\), then \(m\to\infty\).
The limiting lower bound is the expectation under \(\nu\), which
is also the upper bound. Inclusion-exclusion gives total variation
convergence on each finite window. This applies to both the killed
and full-space fields.

In Q §§2–3 the stopped history has exactly this \(K\). The off-target
sleepers are dominated by \(\nu\) by applying the preceding stationary
and domain comparisons to \(V_L\setminus\{w\}\).
Reading particle walks only at a jump and using independent sleep coins
gives the same instruction law, since the selected label depends only
on the past. At any finite stopping history the unused steps remain
independent, as in §1. Thus the comparison used to prove Q (5) does
not require its local conclusion. Q (5) supplies the collection hypothesis
above, giving Q (2) by taking subsequences of \(w/L\) in any compact
subset of Q (1). For the point source, take \(L=k^{1/d}\), the ball
\(U\) of volume \(1/\rho\) centered at the source, and a smaller
concentric closed ball. The strict Green calculation in Q §5 verifies
the witness throughout that smaller ball. This gives precisely the
interior local assertion of L without an inner-radius theorem.

For distinct deterministic centers \(I_L\) in such a compact region,
the expected fraction of windows differing from a coupled upper field
of law \(\nu\) is at most the sum over window offsets of the maximal
one-site deficits. It tends to zero, hence so does the \(L^2\) norm of
this bounded fraction. For \(\nu\), the empirical pattern variance tends
to zero if \(|I_L|\to\infty\). At most
\(|I_L|(2r+1)^d\) ordered center pairs are within sup distance \(r\).
For all others use (R11), then send \(r\to\infty\).
This proves the empirical assertion with no shape assumption on \(I_L\).

## 6. Identification with the fixation threshold

Let \(U_V(x)\) count instructions used at \(x\) in a finite box, zero
outside, for a fixed all-active input restricted to the box. Use common
stacks. These counts increase with the box and with initial counts.
Replay any smaller stabilization, postponing exterior particles, and
use least action from §1. Thus \(U(x)=\sup_V U_V(x)\) is well defined.
Almost surely every direction occurs infinitely often at each site.
Consequently divergence at one site implies divergence at every neighbor,
since the latter receives arbitrarily many arrivals and ends with at
most one particle. For iid Poisson input of mean \(u\), translation
ergodicity of the input and stacks gives a zero-one alternative.
Monotone coupling in \(u\) gives the threshold
\[
 \zeta_c=\inf\{u\ge0:\Pr_u(U(0)=\infty)=1\}.
\]

**Continuous time.** To verify this convention, attach independent clocks
of rate \(1+\lambda\) at each site, one per positive integer rank. At
a ring of rank \(j\), consume the next instruction if at least \(j\)
particles are active there. Ineffective sleeps have no effect on the
physical process. Cumulative counts through each time increase with
the box. At a hypothetical first excess, the two local counts just
before that ring agree. The larger box has received at least as many
arrivals there. Advancing arrivals shows that it too accepts the ring.

In each finite box the same occupation process can be run with independent
particle jump clocks of rate one, ignored during sleep. A particle reaching
\(x\) by time \(T\) from \(y\) has had at least \(|y-x|_1\) jump rings.
For translation-invariant input of finite mean \(u\), this bounds the
expected maximum population at \(x\) through \(T\) by
\[
 C_T=u\sum_{y\in\mathbb Z^d}\Pr\{\operatorname{Poisson}(T)\ge |y|_1\}
 <\infty .
\]
By integrating the clock rates the expected instruction count there
is at most \((1+\lambda)TC_T\). The monotone box limit is finite.
Every relevant rank at \(x\) is bounded by its initial population plus
the sum of the neighboring limiting counts through \(T\). Only finitely
many such rings occur. At each ring the bounded integer counts stabilize
as boxes grow. Applying this also at neighbors gives exact eventual
agreement of histories on each finite window and bounded time interval.
The resulting continuous-time process has total counts \(U\), since
the suprema over boxes and integer times commute. Finite counts give
local fixation and infinite counts give infinitely many jump visits.

**Mean conservation in the finite-count case.** Suppose \(U\) is almost
surely finite at each site for a translation-invariant all-active input
of finite mean \(u\), independent of the stacks. The terminal bits in
increasing boxes stabilize locally, since counts at each site and its
neighbors do. These bits can also be obtained by synchronous rounds.
Use one instruction at each active site and deliver all arrivals at
the end of the round. Any finite space-time window needs only a finite
initial neighborhood. Within a finite box each round can be serialized
by advancing arrivals, so its counts are bounded by \(U\) in the limit.
As limiting round counts are locally finite, each site eventually
stabilizes. These counts dominate every finite-box stabilization by
first excess, using all arrivals from the limiting neighbor counts
as local budgets. They therefore equal \(U\).

Give every initial label an independent infinite walk, with labels
specified by the starting site and the rank there. Choose the jumping
particle by a translation-covariant rule among those active at the
start of the round, for instance by lexicographic order of the labels.
Use its next walk step and independent sleep coins. Conditional on
the past, the unlabelled evolution has just the stack law.

Fix a rank \(j\), supplying independent walks even for absent labels.
Let \(a\) be the probability that rank \(j\) at zero exists and jumps
infinitely often. Let \(N_k\) count all such infinite-jump labels
of rank \(j\) whose \(k\)-th jump ends at zero. Summing over starting
sites by translation invariance gives \(E N_k=a\). The total number
of prescribed rank-\(j\) walks at zero on step \(k\) has expectation
one and second moment at most two, by independence. It dominates \(N_k\).
Cauchy–Schwarz gives \(\Pr(N_k>0)\ge a^2/2\). Yet \(N_k\) eventually
vanishes almost surely, by finiteness of arrivals at zero. Hence \(a=0\).
Countability now gives settlement of every particle. Summing over
labels and final displacements by translation invariance yields mean
terminal occupancy \(u\).

**Infinite counts.** For any translation-invariant all-active input of
finite mean \(u\), the terminal laws in increasing boxes have local
limits by §§3–5. This also holds with any fixed finite additional
list of active particles. Write \(p\) for the limit without that list.
It is translation invariant and dominated by \(\nu\). Its density is
at most \(u\). Indeed exiting particles are lost in finite boxes, and
the mean fraction of occupied sites in cubes tends to its limiting
one-site probability by the interior comparison of §5.

Suppose \(U=\infty\) almost surely. Fix an observation site \(w\).
Keep all except one entry of an extra list fixed. Let \(p_V\) be the
box law with just those fixed entries added. The dependence of the
remaining addition on its position \(i\) satisfies, for interior \(i\),
\[
 \begin{split}
 \left|\left\langle\eta_w,\Big(x_i-\tfrac1{2d}\sum_{j\sim i}x_j\Big)
                            p_V\right\rangle\right|
 &=|\langle\eta_w,(x_i-m_i)E_i D_i p_V\rangle|\\
 &\le\|D_i p_V\|_1=\Pr(i\text{ is unvisited})\longrightarrow 0 .
 \end{split}                                                       \tag{R12}
\]
Here \((x_i-m_i)A_i=0\), \(D_i p_V\ge0\), and \(x_i,m_i\) are stochastic.
An unvisited site has zero instruction count, and adding the fixed
entries only increases counts. Thus the limiting occupancy probability
is bounded harmonic in each list position separately.

Every bounded harmonic function on this lattice is constant. Use
half-lazy walks from adjacent sites. In the coordinate of separation
pair each signed move of either walk with a hold of the other, each
of these four events having probability \(1/(4d)\). Share the moves
in all other coordinates and the remaining holds. The difference
hits zero almost surely by one-dimensional recurrence. Couple identically
thereafter. Boundedness and harmonicity give equal initial values.

By translation invariance, the increase of the one-site probability
from adding the list is now independent of \(w\) too. It is nonnegative
by §3 and its sum over \(w\) is at most the length of the list. Indeed
on common stacks the increased counts cannot decrease the number
of exits. Apply conservation in each finite box, take expectations
and pass to the limit by Fatou. The constant increase must be zero.
Ordered coupling gives equality of the entire limiting local laws.
Adding one active at each site of a finite set \(B\) gives a law
dominating \(\pi_B\) by §§3–5. Letting \(B\) grow shows \(p=\nu\).

In particular, for Poisson input \(u<\zeta_c\) we have \(u\le\rho\)
by mean conservation. For \(u>\zeta_c\) we have \(\rho\le u\) by
the infinite-count result. This proves
\[
                  0<s\le \rho=\zeta_c<1 .                           \tag{R13}
\]
Only strictness of the last inequality uses an external ARW theorem,
Asselah, Forien and Gaudillière, *The critical density for activated
random walks is always less than 1*, arXiv:2210.04779v2, Theorem 1.1.
Their §1.1 defines the threshold via the same Poisson input and
continuous-time visits. The two comparisons need no choice of phase
at equality. Indeed any stationary all-active input of mean \(\rho\)
with either almost sure alternative above has limiting law \(\nu\),
since in the finite-count case the ordered laws have equal marginals.

## 7. General input with no quadrature hypothesis

Take the scaling and assumptions of Q §1. Thus
\(\sigma_L=L^{-d}\sum_x\xi_L(x)\delta_{x/L}\) converges weakly with
total mass to a finite positive measure \(\sigma\). The counts are
deterministic, finite in total and initially active. Put
\(\mu_L=L^{-d}\sum_x S_L(x)\delta_{x/L}\) for the full-space output.
Use exactly the open set \({\cal O}={\cal O}(\sigma)\) in Q (1), taking
all bounded smooth open sets as possible witnesses. We prove
\[
 \begin{split}
 T\sigma&=\rho\mathbf1_{\mathcal O}\,dx+\mathbf1_{{\mathcal O}^c}\sigma,
 \qquad 0\le T\sigma\le\rho\,dx,\qquad \|T\sigma\|=\|\sigma\|,\\
 \mu_L&\ \Longrightarrow\ T\sigma\quad\text{in probability}.
 \end{split}                                                       \tag{R14}
\]
Here \(\|\cdot\|\) is mass for positive measures and total variation
mass for signed measures. For each bounded continuous test convergence
also holds in \(L^2\), with either point evaluations or cell averages.
In particular the source may have unbounded support or a singular part.
A critical plateau may have no strict witness. No assertion of local
equilibrium at each specified site of such a plateau is needed.

### 7.1. A box estimate

Write \(f\) for the density of the absolutely continuous part of
\(\sigma\). For any bounded open box \(B\) we have
\[
       \liminf_{\Pr}\mu_L(B)\ge \int_B\min(f,\rho)\,dx .            \tag{R15}
\]
The notation means the probability of falling below the right side by
any fixed positive amount tends to zero.

For \(\epsilon>0\), add deterministic particles with limiting measure
\(\mathbf1_B[(\rho-f)_++\epsilon]\,dx\). Finite atomic approximation,
rounding locations to the lattice and masses to multiples of \(L^{-d}\),
and then a diagonal choice give such lists. Every point of \(B\) has a
strict witness for the augmented source, using a ball about it within
\(B\). By Q (2) and the empirical assertion proved in §5, the augmented
output mass on \(B\) tends to \(\rho|B|\) in probability. Use inner boxes
and bound the remaining strip by its scaled number of sites.

Couple the **entire** terminal fields in increasing order by §5.
The increase on \(B\) is at most the increase on the whole lattice,
which is exactly the deterministic added mass by conservation. This
pathwise bound gives (R15) with error \(\epsilon|B|\), then let
\(\epsilon\downarrow0\). A bound only on the expected increase would
not justify this argument for a fixed positive added mass.

### 7.2. Partial balayage for compact sources

First assume \(\sigma\) has compact support and mass \(M>0\). For
\(\mathcal L=-\Delta/(2d)\) use the fundamental solution
\[
 F(x)=\begin{cases}
 -|x|,&d=1,\\
 -(2/\pi)\log|x|,&d=2,\\
 2|x|^{2-d}/((d-2)\omega_d),&d\ge3,
 \end{cases}
\]
where \(\omega_d\) is the unit ball volume. The radial flux gives
\({\cal L}F=\delta_0\), with a derivative jump in dimension one.
Take the limiting value at the pole. Smooth \(\sigma\) to \(f_j\,dx\)
using one nonnegative smooth radial probability density supported
in the unit ball, rescaled to radius \(1/j\). Write
\(P=F*\sigma,\ P_j=F*f_j\). Then \(P_j\uparrow P\) pointwise.
The spherical average of the radial kernel at distance \(r\) and
averaging radius \(h\) is \(F(\max(r,h))\) in radial notation.
This follows by harmonic averaging outside the sphere and radial
harmonicity inside, or by direct averaging in dimension one. The
possible negative values are bounded below locally on these supports.

Choose a common source ball \(B(0,a)\). For fixed \(j\) take
\(H>\rho\) dominating \(f_j\), and put \(b=a(H/\rho)^{1/d}\).
The nonnegative compactly supported \(C^1\) function
\[
 W(x)=2\int_{\min(|x|,b)}^b
           s^{1-d}\big(H\min(s,a)^d-\rho s^d\big)\,ds
\]
satisfies \({\cal L}W=H\mathbf1_{B(0,a)}-\rho\mathbf1_{B(0,b)}\)
by radial differentiation. Put \(h_\epsilon(t)=\min(1,\max(0,t/\epsilon))\),
\(H_\epsilon(t)=\int_0^t h_\epsilon(s)\,ds\).
Minimize over \(H^1_0(B(0,2b))\) the functional
\[
 \int_{B(0,2b)}\left(\frac{|\nabla v|^2}{4d}-f_jv+\rho H_\epsilon(v)\right)dx .
\]
Poincaré's inequality gives coercivity. Convexity and the midpoint
identity for the quadratic part make a minimizing sequence Cauchy.
Continuity gives a minimizer \(v_\epsilon\), satisfying
\({\cal L}v_\epsilon=f_j-\rho h_\epsilon(v_\epsilon)\).
Testing with the negative part, then testing the difference from
the equation for \(W\) with \((v_\epsilon-W-\epsilon)_+\), gives
\(0\le v_\epsilon\le W+\epsilon\). In the upper test the absorption
equals \(\rho\) on its positive set. The same comparison of two
equations gives \(v_{\epsilon'}\le v_\epsilon\) for
\(0<\epsilon'<\epsilon\).

Let \(\epsilon\downarrow0\) through a sequence. Dominated convergence
gives an \(L^2\) limit \(u_j\), and the absorption has a subsequential
weak \(L^2\) limit \(m_j\). Thus
\[
 0\le u_j\le W,\quad {\cal L}u_j=f_j-m_j,\quad
 0\le m_j\le\rho,\quad m_j=\rho\ \text{a.e. on }\{u_j>0\}.
\]
The last assertion follows from pointwise saturation on that set.
The equation forces \(m_j=0\) outside the closed \(b\)-ball, so
zero extension preserves the equation. Testing by a cutoff equal
to one near the supports gives \(\int m_j=M\). Transferring derivatives
from the compactly supported \(u_j\) gives
\(u_j=F*{\cal L}u_j=P_j-F*m_j\). This representative is \(C^1\)
because \(F,\nabla F\) are locally integrable and the densities are
bounded with compact support.

In fact the supports are bounded independently of \(j\). Outside
\(B(0,a+1)\), \(|\nabla P_j|\le C_d M\), and everywhere
\(|\nabla(F*m_j)|\le C_d(M+\rho)\) by splitting at distance one.
If \(u_j(x)>0\) and \(|x|>2(a+1)\), then
\(u_j(y)-\rho|y-x|^2\) is harmonic in
\(B(x,|x|/2)\cap\{u_j>0\}\). It is nonpositive on the zero-set
part of its boundary. The maximum principle gives a point on the
sphere with \(u_j(y)\ge u_j(x)+\rho |x|^2/4\). The gradient bound
along the segment limits this gain to \(C_d(M+\rho)|x|/2\).
This confines all \(u_j\), hence all \(m_j\) by the equation.

Take a subsequence \(m_j\,dx\Rightarrow m\). Then \(0\le m\le\rho\,dx\)
and \(\|m\|=M\). Truncation near the pole with the uniform density
bound gives pointwise convergence of \(F*m_j\) to \(F*m\), locally
uniform by the gradient bound. We obtain a nonnegative lower
semicontinuous compactly supported representative
\[
    u=P-F*m=\lim_j u_j,\qquad {\cal L}u=\sigma-m,\qquad
    \Omega=\{u>0\}.
\]
Each compact subset of \(\Omega\) eventually lies in \(\{u_j>0\}\).
Indeed the increasing open superlevel sets of \(P_j-F*m\) at a
sufficiently small positive threshold cover that compact set, and the
other potential converges uniformly there. Thus \(m=\rho\,dx\) on \(\Omega\).

### 7.3. Contact points and strict witnesses

Write \(Z=\{u=0\}\). For \(z\in Z\) we have
\[
   \int_{B(z,r)}u\,dx\le C_d\rho r^{d+2},
       \qquad \sigma(B(z,r))\le C_d\rho r^d .                      \tag{R16}
\]
For the first bound apply the mean inequality to
\(u_j(x)-\rho|x-z|^2\), superharmonic by its equation, then Fatou.
For the second test \({\cal L}u=\sigma-m\) by a smooth cutoff equal
to one on the ball, supported on the doubled ball, between zero and
one with second derivatives bounded by \(C_dr^{-2}\). In particular
\(\sigma|_Z\) is absolutely continuous, since a cover of a null subset
of \(Z\) by balls can be recentered there at most doubling the radii.

At Lebesgue almost every \(z\in Z\), the set \(Z\) has density one
and \(r^{-d}(\sigma-m)(z+r\,\cdot)\) converges locally weakly to a
constant density by differentiation of measures. Put \(v_r(x)=r^{-2}u(z+rx)\).
By (R16), on \(B(0,2)\) the \(L^1\) norms of \(v_r\) and total variation
masses of \({\cal L}v_r\) are bounded uniformly. To see uniform
integrability on \(B(0,1)\), subtract
\(F*(\mathbf1_{B(0,2)}{\cal L}v_r)\). These potentials are uniformly
integrable on \(B(0,2)\) by absolute continuity of the integral of
\(|F|\) on \(B(0,4)\), applied to translates of a small set.
The remainder is harmonic with bounded \(L^1\) norm, hence bounded
on the unit ball. Density one gives \(v_r\to0\) in measure, hence
in \(L^1\) on that ball. Thus \({\cal L}v_r\) tends to zero there
in distributions. Since it is exactly the rescaled signed measure
above, the limiting density vanishes. This proves \(m|_Z=\sigma|_Z\).

We now show \(\Omega={\cal O}\) pointwise, including at poles.
For each smooth bounded \(U\ni y\) the Dirichlet representation gives
\[
 \int_U G_U(y,x)(f_j(x)-\rho)\,dx
       \le u_j(y)-E_yu_j(X_{\tau_U})\le u_j(y).
\]
Here \(X\) has generator \(-{\cal L}\). One may mollify the global
equation and pass to the limit using continuity of \(u_j\) and bounded
densities against the integrable Green kernel. Lower semicontinuity
of the zero-extended nonnegative kernel and weak convergence of \(f_j\,dx\)
give \(\int G_U(y,x)\,d\sigma(x)-\rho e_U(y)\le u(y)\).

For the converse, enclose the supports strictly inside a ball \(C\).
For any bounded open \(U\) and \(x,y\in U\), use
\[
            G_U(y,x)=F(y-x)-E_y F(X_{\tau_U}-x).
\]
This follows by the Dirichlet formula on smooth sets and then by
smooth increasing inner exhaustion. Exit times increase to \(\tau_U\)
by path continuity. The exit locations stay uniformly away from a fixed
interior pole once its neighborhood lies in the exhaustion. The formula
holds with extended diagonal values. Integrating it for \(C\) gives
\(u(y)=\int_\Omega G_C(y,x)\,d(\sigma-m)(x)\), since \(u=0\) on
\(\partial C\) and the measures agree on \(Z\).
For \(x,y\in\Omega\), the strong Markov property gives
\[
 G_C(y,x)=G_\Omega(y,x)+E_yG_C(X_{\tau_\Omega},x).
\]
Integrate separately against \(\sigma|_\Omega\) and \(m|_\Omega\).
At every exit location in \(Z\) the two integrals against the last
kernel agree. Both are bounded by \(\rho\sup_C e_C\) via the integral
against \(m\). Thus no subtraction of infinite exit terms occurs.
Consequently
\[
 u(y)=\int_\Omega G_\Omega(y,x)\,d\sigma(x)-\rho e_\Omega(y)>0
                   \qquad (y\in\Omega).
\]
Monotone convergence in a smooth inner exhaustion gives a strict
witness for every such \(y\). This proves the claimed equality and
identifies \(m\) by the first line of (R14), independently of the
subsequence.

### 7.4. Convergence and arbitrary finite measures

For compact sources, take any open \(G\) and all disjoint interiors
of dyadic cubes of side \(2^{-k}\) with closures inside
\(G\cap(-k,k)^d\). On cubes whose closures are also in \({\cal O}\),
use the empirical theorem of §5 to obtain limiting mass \(\rho\)
times volume. Elsewhere use (R15). These lower bounds in probability
add for the finite family at fixed \(k\). The deterministic sums tend
to \(m(G)\) by dominated convergence. Grid boundaries have zero
\(m\)-mass, and almost every point of \({\cal O}\cap G\) eventually
lies in a cube of the first kind. Off \({\cal O}\) the density of
\(m\) equals \(f\le\rho\) almost everywhere, and throughout space
\(\min(f,\rho)\) is bounded above by the density of \(m\).
Therefore \(\liminf_{\Pr}\mu_L(G)\ge m(G)\).
The total masses converge deterministically to \(M\), so complements
give upper bounds on closed sets. This yields convergence on each box,
also in \(L^2\) by boundedness. The case \(M=0\) follows directly.

Order of compact sources implies order of the corresponding \(T\sigma\).
Indeed the strict sets are nested, the larger output is saturated on
its strict set, and outside it both sources are unchanged. Comparing
two sources to their common part, defined by the smaller of their
densities relative to their sum, gives by mass conservation
\[
                \|T\sigma-T\sigma'\|\le\|\sigma-\sigma'\| .          \tag{R17}
\]
For general finite \(\sigma\) restrict to growing balls of radii \(R\)
with zero boundary mass. The outputs for the restrictions increase
to their unique total variation limit by (R17). It has the original
mass. Their strict sets exhaust \({\cal O}(\sigma)\), since every
bounded witness eventually lies in the truncation ball. Thus the
same formula (R14) and contraction (R17) hold in general.

Restrict the lattice inputs to \(|x|<LR\) at these continuity radii.
They converge in the required scaling to the restricted sources.
The full ordered coupling in §5 gives total variation mass of the
difference of outputs exactly equal to the discarded scaled mass,
which tends to \(\sigma(\{|x|\ge R\})\). Take the input limit first
and then \(R\to\infty\). This proves convergence on boxes in general.
Finitely many small boxes inside a large cube approximate any bounded
continuous test by uniform continuity there, also for cell averages.
The residual outside the cube has arbitrarily small limiting mass.
The same approximation works uniformly over tests bounded by one
with Lipschitz constant at most one. This proves the weak convergence
in probability and the stated \(L^2\) convergence.

In particular \(T\sigma=\sigma\) whenever \(\sigma\le\rho\,dx\).
If random input is independent of the stacks and converges under this
scaling in probability to a deterministic finite measure, the conclusion
in probability follows by conditioning along almost surely convergent
subsequences. Uniform integrability of squared total masses suffices
for the corresponding \(L^2\) conclusion.
