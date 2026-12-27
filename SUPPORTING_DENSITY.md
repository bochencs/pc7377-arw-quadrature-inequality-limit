# From the point-source sleeper measure to the visited set

This self-contained supplement identifies the point-source aggregate density for PC-7377 (`PROOF.md`). Let \(d\ge1\) and
\(0<\lambda<\infty\). Use rate-one simple symmetric walks, with sleep
rate \(\lambda\) for a lone active particle. Start with finitely many
active particles and no sleepers. Write \(\mathcal V\) for the set
ever visited, including the starting sites, and \(S\) for the terminal
sleeper set. Write \(B(z,r)\) for a **closed** Euclidean lattice ball
and \(\omega_d\) for the volume of the continuum unit ball.

## 1. Statements and logical order

For \(n\) particles at zero put
\[
 L=n^{1/d},\qquad b=(\rho\omega_d)^{-1/d},\qquad R=bL .
\]
We use the point-source specialization of the quadrature argument,
with \(\rho\) the density of the wired bulk law. In particular we
do not assume any identification of \(\rho\) with a growth density.
The input is weak convergence in probability of
\[
  L^{-d}\sum_{x\in S}\delta_{x/L}
       \ \longrightarrow\ \rho\,\mathbf1_{\{|z|<b\}}\,dz.                 \tag{D1}
\]
Indeed, take the single atom \(\sigma=\delta_0\) in (1)–(3) of
the quadrature proof. In the continuum ball \(U=\{|z|<b\}\)
the radial derivative of \(G_U(z,0)-\rho e_U(z)\) at \(0<r<b\)
equals \(2\rho r-2r^{1-d}/\omega_d<0\). This follows from radial
flux for \(-\Delta/(2d)\) and \(e_U(z)=b^2-|z|^2\). The excess
vanishes at \(b\) and is strictly positive inside, with the inward
limit at zero, possibly infinite. The ball has mass one at density
\(\rho\). These facts suffice for (3), before any shape assertion.

We prove a local estimate independently of (D1). Constants
\(c,C,\alpha>0\) depend only on \(d,\lambda\). For **any** finite
active input and any ball \(B(z,r)\) free of input, \(r\ge1\),
\[
 \Pr\{z\in\mathcal V,\ |S\cap B(z,r)|\le\alpha r^d\}
                           \le C e^{-cr}.                                 \tag{D2}
\]
This holds also with killing upon exit from any finite box containing
that ball and the input. If every source lies in \(B(0,a)\) then
\[
 \Pr\{\mathcal V\not\subset B(0,a+2r),\
                |S\setminus B(0,a)|\le\alpha r^d\}
       \le C(1+a+r)^{d-1}e^{-cr}.                                        \tag{D3}
\]
For the finite-box version of (D3) one may require that the box contain
\(B(0,a+3r+1)\).

For the point source let \(V=\{x\in\mathbb Z^d: |x|<R\}\) and
\(D=B(0,(1-\epsilon)R)\), where \(0<\epsilon<1\).
Let \(J(y)\) count departures by jumps from \(y\), including an exit
jump. In a separate experiment for each \(y\) kill on exit from \(V\)
and set aside all particles reaching \(y\), including any initially
there. Let \(K(y)\) count the particles set aside. With a constant
\(c_\epsilon>0\),
\[
 \Pr\{\min_{y\in D}J(y)\ge c_\epsilon L^2\}\longrightarrow1,
 \qquad
 \sup_{y\in D}\Pr\{K(y)<c_\epsilon L\}\longrightarrow0 .                    \tag{D4}
\]
The first assertion holds both for killing on exit from \(V\) and for
the full lattice. Only the first assertion is needed for the inner
radius. The second records the uniform one-target version.

Consequently on the full lattice
\[
 \Pr\{D\subset\mathcal V\subset B(0,(1+\epsilon)R)\}\longrightarrow1,
 \qquad \frac{n}{|\mathcal V|}\longrightarrow \rho
                 \quad\text{in probability and in every finite }L^p,
                 \quad p\ge1 .                                          \tag{D5}
\]
This includes both endpoints in dimension one. It identifies the
constant \(\zeta_a\) appearing in the two questions. A quantitative
higher-dimensional shape theorem was also given in PC-7374, issue
#5294. We do not use it here.

## 2. Marked addition and the first visit to a site

A finite box here may be any finite subset of the lattice with
killing on exit, including a discrete Euclidean ball. In such a box,
let \(N\) count all traversals separately on each
directed edge, including labeled exits. The following coupling compares
the **laws** of the outputs \((S,N)\) and \((S',N')\) before and after
adding one more active particle at \(i\). Given the old output, start a
walk at \(i\) with a fresh independent full simple-walk path. It can
stop at a vacant site to put one sleeper there, or stop at the exit.
Its edge counts are exactly \(N'-N\), and that one insertion, if any,
is the only change to \(S\). Thus for any window \(B\) in the box,
\[
 \Pr\{S'\cap B\ne S\cap B\mid S,N\}
       \le \Pr_i\{\text{free walk hits } B \text{ before exit}\}.          \tag{D6}
\]
The stopping rule uses fresh uniforms and the prefix so far.
At any site never visited in the **old** output, its conditional
probability of stopping there, before taking the next step, is exactly
\(s=\lambda/(1+\lambda)\).

Here are details of the extension of the finite comparison in
[Supporting Restoration Supplement](SUPPORTING_RESTORE.md) (R1)–(R6) that supplies this stopping rule.
Give each directed edge \(e\) its own variable \(y_e\), multiplying
each trajectory weight by \(y^N=\prod_e y_e^{N_e}\). Stabilization
uses the ordinary independent site instructions. With fixed stacks,
the number of instructions used at every site is the same for any
legal stabilizing order, hence so is \(N\). Indeed an arrival can
move before a legal local instruction without changing the resulting
state. With the order \(0<\mathrm{sleep}<1<2<\cdots\) the local maps
are increasing on their legal domains. At a first attempted excess
over stabilizing instruction counts, the site has used the same
number of instructions with at most the stabilizing arrivals. It must
be stable, which rules out the excess. Prescribed jumps toward the
sink give a uniform positive chance of termination in boundedly many
steps at fixed input and box. Earlier additions can be brought to
the start, with unused stacks fresh at every finite stopping history.

For a subset \(W\) of the box discard trajectories entering a deleted
site. For real marks \(0\le y_e\le1\), write \(x_j\) for the marked
operator adding at \(j\) and stabilizing on \(W\), on column vectors
indexed by sleeper sets. These operators commute by the preceding
argument. Put \(t=(1-s)/s\) and
\[
 m_j=\sum_{e:j\to\dagger}P_e y_e I+
             \sum_{e:j\to l\in W}P_e y_e x_l,\qquad
 z_j=(1+t)x_j-tm_j ,
\]
where \(P_e=1/(2d)\) and \(\dagger\) denotes a true exit.
Two active particles force a jump before sleeping, while one
arrival at a vacancy can sleep immediately. Thus
\(x_j(x_j-m_j)=0\) and \(z_j\) inserts a sleeper at a vacancy.
The commutative algebra with these relations identifies with
the column space by acting on the empty configuration.
In fact for \(x_H=\prod_{i\in H}x_i\), the equations
\(x_H x_j=x_H m_j\), \(j\in H\), express the repeated products
in the squarefree span. The linear system is invertible since
its transition matrix is bounded entrywise by the transient
walk restricted to \(H\). Thus the dimension is at most \(2^{|W|}\),
and the squarefree products of \(z_j\) already give all basis
vectors.

Set \(D_j^W\) equal to substitution \(x_j=0\) into the smaller
algebra on \(W-j\), leaving the other active variables unchanged.
This respects the relations. On active inputs it retains exactly
the trajectories avoiding \(j\), including at the start. Write
\(E_j\) for extending by vacancy, \(\Pi_{j0},\Pi_{j1}\) for extracting
the vacant and occupied components and erasing \(j\), respectively.
Let \(M_j^W\) denote \(m_j\) after substitution. Then
\[
 D_j=\Pi_{j0}-t M_j\Pi_{j1},\qquad A_j=I-E_jD_j\ge0 .
\]
All entries here are absolutely summable power series in the marks.
Indeed the stabilization matrices have nonnegative coefficients
and column sums at most one at unit marks. Finite sums, products
and scalar multiples preserve absolute summability. Thus identities
of these matrices for all real marks in the open cube hold
coefficientwise. From now on all inequalities are coefficientwise,
including the sleeper coordinate.

The cone \(r\ge0,\ D_j r\ge0\) for every \(j\) contains every
active-input law and is preserved by \(A_k\). To check this,
\(D_k A_k=0\), and for \(j\ne k\)
\[
 D_j^W A_k^W=A_k^{W-j}D_j^W+
 t\big(M_j^W E_k^{W-j}-E_k^{W-j}M_j^{W-k}\big)\Pi_{j1}^{W-k}D_k^W .
\]
This follows by commuting the substitutions and expanding
\(D_j^W E_k^W\). The difference in parentheses counts trajectories
of a jump from \(j\) and subsequent stabilization that avoid \(j\)
but visit \(k\), initially vacant. Even the traversal counts
agree on the common trajectories. It follows that
\(T_j=I-s E_jD_j=(1-s)I+sA_j\) preserves the cone, and
\(0\le s E_jD_j r\le s r\) there. The kernel of substitution is
the ideal generated by \(x_j\), since the quotient by \(x_j\)
is exactly the smaller algebra. Thus \((x_j-m_j)A_j=0\),
giving the identity
\[
                 x_j r=s z_j E_jD_j r + m_j T_j r.                    \tag{D7}
\]

Start with \(r\) equal to the marked old law. Keep its sampled
output \(a=(S,N)\) fixed. At the current site \(j\) stop and add
a sleeper with probability \((s E_jD_jr)(a)/r(a)\), where
evaluation at \(a\) means coefficient extraction. Only positive
denominators occur with positive probability. Otherwise replace
\(r\) by \(T_j r\) and take the next independent walk step.
Exit ends the procedure. For a fixed surviving prefix, the
mass of each old output is its current coefficient times the
product of the step probabilities, by subtraction at each test.
In (D7) the first term inserts at a vacancy. The second records
the next traversal and continues this recursion. The unexpanded
mass after \(k\) steps is at most the free survival probability,
which tends to zero. Thus (D7) gives exactly the asserted new
joint law and proves (D6).

A site \(j\) unvisited in the old output is vacant and has no
old departure. Every term of \(M_j\) contains a marked departure
from \(j\), so its correction has zero coefficient at \(a\).
This gives the exact probability \(s\), even if the current walk
has already been at \(j\) on its own prefix.

Insert the sources one by one, in a fixed order. The set visited
is determined by the starting sites and the traversal counts.
Thus it is the union of the incremental paths inside the box,
jointly in law with the terminal sleepers. Every success inserts
a permanent sleeper in this coupling. For a fixed source-free
set \(F\), let \(A_F=|\mathcal V\cap F|\), \(S_F=|S\cap F|\).
Assign independent Bernoulli \(s\) trials to successive first visits
of distinct sites of \(F\), taking them from a preassigned list.
With \(C_0=4/s\), every integer \(m\ge1\) satisfies
\[
        \Pr\{ A_F>C_0m,\ S_F\le m\}\le e^{-c_0m}.                       \tag{D8}
\]
The event forces at most \(m\) successes in the first
\(\lfloor C_0m\rfloor\) trials, with mean at least \(3m\).
A binomial tail bound applies without conditioning on how many
trials are used.

In dimension one, a hit of \(z\) from outside \(B(z,r)\) entails
at least \(\lfloor r\rfloor+1\) distinct visits there. Use
\(m=\lceil\alpha r\rceil\) in (D8), with \(\alpha<1/(2C_0)\).
This proves (D2) for large \(r\) on the line.

## 3. A hit in a source-free ball

For \(d\ge2\) take \(l(m)=K m^{1/d}\) with a large fixed
\(K\ge16\). Inside the source-free ball consider a concentric ball
of radius \(a>2l(m)\). Suppose at most \(C_0m\) of its sites
were visited by the previous incremental paths. On a first entry
of the next path into \(B(z,a-l(m))\), the conditional chance
of inserting a sleeper in \(B(z,a)\) before reaching
\(B(z,a-2l(m))\) is at least \(p=s/2\). Condition up to the
entry before testing for sleep there.

In fact, with \(l=l(m)\), the entry site \(x\) satisfies
\(a-l-1<|x-z|\le a-l\). Its \(l/2\)-ball lies in the outer
ball and misses the inner one. For a free continuation \(X\)
from \(x\) and \(k=\lfloor l^2/64\rfloor\),
\[
 \Pr\{\max_{j\le k}|X_j-x|>l/2\}\le4k/l^2,\qquad
                  \sup_y\Pr(X_k=y)\le C_d k^{-d/2}.
\]
The first inequality is the submartingale bound for the squared
distance. For the second, integrate the \(k\)-th power of
\(\big|d^{-1}\sum_j\cos\xi_j\big|\) on the frequency torus.
It attains one only at zero and the all-\(\pi\) point and has
quadratic decay there. Thus for large \(K\) the free segment
stays in the \(l/2\)-ball and ends at a site outside the old
visited set with probability at least \(1/2\), since the old sites
there cost at most \(C_0m C_d k^{-d/2}\). On this event an earlier
stop already succeeds, and on survival the test at the end has
probability \(s\). The free continuation is independent of the
future uniforms.

Call each such first entry under the cap on earlier visited sites
an attempt. A success is a stop as above, so a successful path cannot
reach the inner ball. For any integer \(M\ge1\), retain the first
\(M\) attempts, padding missing attempts by successes. The probability
of more than \((1-p/2)M\) failures is at most \(e^{-c_1 M}\).
Indeed, conditional on the preceding attempts, first expose the
history until the next qualifying entry, or the end of all paths.
The conditional success probability is at least \(p\).
The iterated exponential moment bound is therefore the same upper
bound as for the lower tail of a binomial with parameters \(M,p\).
This argument does not condition on the eventual cap.

Let \(H(a)\) count incremental paths meeting \(B(z,a)\).
Then \(S_{B(z,a)}\le H(a)\). For large \(r\), set
\[
 m=\lceil\alpha r^d\rceil,\quad M_0=\lceil4m/p\rceil,\quad
 a_0=r-l(m),\quad \beta=1-p/2,\quad \delta=1/(4C_0).
\]
On \(S_{B(z,r)}\le m\), except for probability at most \(e^{-c_0m}\),
the cap in the original ball holds by (D8). If \(H(a_0)>M_0\)
as well, the first \(M_0\) attempts at radius \(r\) have at most
\(m\) successes. Hence
\[
          \Pr\{S_{B(z,r)}\le m,\ H(a_0)>M_0\}\le C e^{-cm}.
\]
Until \(M_j\le\delta r\), use
\[
 M_{j+1}=\lfloor\beta M_j\rfloor,\qquad a_{j+1}=a_j-2l(M_j).
\]
The total radius loss, including the first step, is at most
\(K m^{1/d}+2K M_0^{1/d}/(1-\beta^{1/d})\). Choose \(\alpha>0\)
small enough that this is less than \(r/2\) for all large \(r\).
Thus every layer is available.

On \(H(a_j)\le M_j\), (D8) bounds the joint event of a violation
of the cap \(C_0 M_j\) by \(e^{-c_0 M_j}\). With the cap, at
most \(M_j\) attempts occur, and every path that reaches the
next ball is a failure. Consequently
\[
 \Pr\{H(a_j)\le M_j,\ H(a_{j+1})>M_{j+1}\}\le C e^{-c M_j}.
\]
At the first index \(J\) with \(M_J\le\delta r\), one has
\(M_J\ge\beta\delta r-1\), since \(M_0>\delta r\) for large \(r\).
Apply (D8) once more on \(H(a_J)\le M_J\).
There are \(O(\log r)\) steps, so outside probability \(C e^{-cr}\)
the initial small-mass event implies
\[
             A_{B(z,a_J)}\le C_0 M_J\le r/4,\qquad a_J>r/2 .
\]
A path from outside the original ball to \(z\) must visit at least
\(\lfloor a_J\rfloor+1\) distinct sites in this last ball.
This contradiction proves (D2). Enlarging \(C\) covers bounded radii.

For a fixed input of \(n\) particles on the full lattice a finite
stabilization exists almost surely. At a multiply occupied site
prescribe a jump in the first positive coordinate direction,
continuing from the destination if it was occupied. Within \(n\)
steps a vacancy is reached, increasing the number of occupied sites.
Repeat until all occupied sites are singletons, then prescribe sleep
to every active singleton. A legal rule trying this has uniformly
positive chance of completion in each block of \(n^2+n\) instructions.
Least action as in §2 applies to every pair of finite legal runs.
Boxes with the same instructions therefore agree with a full
stabilizing run once they contain it. This proves the full-space
bound, with the same constants. For (D3) a first crossing supplies
a visited site \(z\) with \(a+2r<|z|\le a+2r+1\).
Its \(r\)-ball lies outside \(B(0,a)\). Sum (D2) over this
deterministic shell, which has at most \(C(1+a+r)^{d-1}\)
sites by comparison with disjoint unit cubes.

## 4. A simultaneous bound on the sleeper potential

Let \(G=(I-P_V)^{-1}\) be the killed discrete simple-walk Green
matrix in \(V=\{|x|<bL\}\). Count visits before exit, including time
zero. Its symmetry and the stopped squared-displacement martingale give
\[
 m_y=\sum_{x\in V}G(x,y)=E_y\tau_V
       =b^2 L^2-|y|^2+O(L),\qquad
 g_y=G(y,y)\le d\lceil bL\rceil .                                      \tag{D9}
\]
Indeed exit is almost surely finite with finite mean, and the exit
radius lies in \([bL,bL+1)\). For the diagonal bound project to the
first coordinate until it reaches \(\pm H\), \(H=\lceil bL\rceil\).
The expected number of visits to \(y_1\) from \(y_1\) before then is
\(d(H^2-y_1^2)/H\) by the one-dimensional linear Green function with
slope drop \(2d\). The projected count dominates the original one.

For the full-space field \(f=\mathbf1_S\), we claim that for every
\(\eta>0\), with probability tending to one,
\[
     \sum_{x\in V}G(x,y) f(x)\le \rho m_y+\eta L^2
                            \quad\text{for every }y\in V .               \tag{D10}
\]
Here it is important to smooth on a fixed fraction of the diffusive
scale **before** taking a supremum. Write \(p_t\) for the free heat
kernel with generator \(P-I\). For each fixed \(a>0\),
\[
     \sup_{z\in V}(p_{aL^2}*f)(z)\le\rho+o_{\Pr}(1).
\]
In fact \(L^d p_{aL^2}(x)\) differs uniformly in \(x\) by \(o(1)\)
from the Gaussian density with covariance \((a/d)I\) at \(x/L\).
In Fourier inversion rescale the frequencies by \(1/L\). The
multiplier is
\(\exp(-aL^2d^{-1}\sum_j(1-\cos(k_j/L)))\) on the rescaled torus.
After extension by zero it converges in \(L^1\) by Gaussian domination.
The total rescaled sleeper mass is one. Thus (D1), applied to a finite
net of translates of that Gaussian and then using uniform continuity
in the translation, gives the assertion. Each limit integral is at
most \(\rho\).

The killed heat semigroup \(H_t=\exp(t(P_V-I))\) integrates to \(G\).
Its integral through \(aL^2\) applied to \(f|_V\) is bounded by \(aL^2\).
The rest is \(G H_{aL^2}(f|_V)\), bounded by
\(G[(p_{aL^2}*f)|_V]\) since killing only removes paths. Use (D9)
and choose \(a<\eta/2\). This proves (D10).

The same bound holds for the field from ordinary stabilization killed
on leaving \(V\), simultaneously for all \(y\). It also holds for
the sleeper field in each collection experiment, with a failure
probability bounded uniformly in the target. Indeed the event of
violating (D10) is increasing. These laws are dominated on \(V\) by
the full-space law, by restoring killed jumps as in [Supporting Restoration Supplement](SUPPORTING_RESTORE.md)
(R8), first inside \(V\), then in growing boxes. In a collection
experiment away from zero, redirect all options leading to the target
to the sink. At zero the collection experiment leaves the empty
field. This comparison uses only active inputs. It requires no union
over collection experiments.

For clarity, the restoration argument at a single directed option
can also be read off §2. At that option return the particle to its
destination \(w\) with probability \(\theta\), killing it otherwise.
Let \(p_\theta(y)\) be the resulting output vector with one variable
marking the number of these kills. All other marks are set to one.
At unit marks \(r=\partial_y p_\theta(1)\) belongs to the cone since
\[
 D_j(1)r=\partial_y[D_j(y)p_\theta(y)]_{y=1}
                 +t M'_j(1)\Pi_{j1}p_\theta(1)\ge0 .
\]
The derivatives are finite since each kill consumes one particle.
Differentiate trajectory weights at each use of this option. Given
the past at that decision the return case adds one active at \(w\)
to the kill case. By commutation and fresh suffixes the difference
of the terminal laws is \(x_w-I\) applied to the latter law.
Summation therefore gives
\(\partial_\theta p_\theta(1)=(x_w-I)r/(1-\theta)\)
for \(0<\theta<1\), since the kill branch has probability
\(1-\theta\) upon selection. Prescribed escape paths give geometric
instruction tails locally uniformly in \(\theta\), including at the
endpoints. Thus differentiation inside the interval and endpoint
continuity follow by summing finite trajectories. At unit marks
(D7) gives ordered insertion for any cone vector by the same recursion,
normalizing a nonzero vector first. Hence the derivative pairs
nonnegatively with increasing sleeper tests. This proves the required
restoration comparison.

## 5. Filling the inner ball

For \(\mu_y=nG(0,y)\) there is a constant \(0<\delta<1/4\) such
that for all sufficiently large \(n\)
\[
        (1-\delta)\mu_y\ge \rho m_y+4\delta L^2
                       \qquad (y\in D).                                  \tag{D11}
\]
To see this, on every sequence with \(y/L\to z\),
\(|z|\le(1-\epsilon)b\), the lower Green estimate (4) of the
quadrature proof gives
\(\liminf L^{-2}\mu_y\ge G_U(z,0)\), with the same ball \(U\)
as in §1. In this particular case that estimate follows directly
by taking the lazy walk with holding probability \(1/2\).
At step \(\lfloor t L^2\rfloor\), \(t>0\), the free transition
probability times \(L^d\) tends to the Gaussian density at \(z\)
with covariance \(tI/(2d)\) by Fourier inversion. Conditional on
the endpoints the rescaled path converges to the corresponding
Brownian bridge. On any initial fraction of time strictly below one,
the ratio of the remaining free transition probability to the
endpoint probability is bounded and converges on compact scaled
positions by the same local limit. The invariance principle gives
the bridge there, and reversal gives tightness up to the final time.
Staying in the open ball is an open path event. Thus the scaled
killed transition probability has lower limit at least the killed
Brownian density. Fatou in \(t\) gives the claimed estimate, since
both lazy and Brownian time changes multiply Green functions by two.
This includes the diagonal where \(G_U(0,0)\) can be infinite.
Now the strict gap from §1 has a positive minimum on the compact
inner ball. Together with (D9) and subsequence compactness this
gives (D11).

Give each initial label an independent infinite simple-walk path.
In the killed stabilization reveal the next step of a label only
when it jumps. Use independent sleep decisions, with the acting
label chosen using only revealed history. This has the instruction
law. Conditional on the finite stopped history the unused suffixes
are independent walks from the stopping sites, by conditioning on
each possible such history.

For each \(y\), let \(Z_y\) count visits to \(y\) on all the original
free paths before exit. Let \(U_y\) count the visits on the suffixes
from terminal sleepers before exit, including their starting sites.
With \(S'\) the killed terminal sleeper set and \(\mathcal F\) the
stopped history,
\[
 J(y)=Z_y-U_y,\qquad E Z_y=\mu_y,\qquad
 u_y=E[U_y\mid\mathcal F]=\sum_{x\in S'}G(x,y).
\]
Every consumed step corresponds to one visit at its departure site.
In a collection experiment at \(y\), instead \(Z_y=U_y+W_y\), where
\(W_y\) counts visits on the suffixes from the collected particles.
Then \(E[W_y\mid\mathcal F]=K(y)g_y\). No step departs from \(y\)
in this experiment.

A single walk's visit count \(Y\) is zero on a miss and conditionally
geometric on the positive integers with mean \(g_y\) on a hit.
Thus, for \(|v|\le1/4\),
\[
       \log E e^{v(Y-EY)/g_y}\le C v^2 EY/g_y.
\]
Indeed the conditional tail of \(Y/g_y\) is bounded by \(e^{1-t}\)
at \(t\ge0\), so its quadratic exponential remainder is bounded
by \(C v^2\). Multiply by the hit probability \(EY/g_y\) and use
\(\log(1+x)\le x\). Independence within each sum and exponential
Markov bounds with a small fixed parameter of the appropriate
sign now give, for \(y\in D\),
\[
 \Pr\{Z_y<(1-\delta)\mu_y\}\le e^{-c L},\qquad
 \Pr\{U_y>u_y+\delta L^2\mid\mathcal F\}\le e^{-cL}.
\]
Here \(g_y\le CL,\ u_y\le m_y\le CL^2,\ \mu_y\ge4\delta L^2\).
Likewise when \(K(y)g_y\le\delta L^2\),
\(\Pr\{W_y\ge2\delta L^2\mid\mathcal F\}\le e^{-cL}\).

Take \(\eta=\delta\) in (D10). For ordinary killed stabilization
apply (D10) once and sum the exponential bounds over \(O(L^d)\)
targets. By (D11) all the differences \(Z_y-U_y\) are then at
least \(2\delta L^2\) with probability tending to one. Replay this
killed stabilization on the full lattice, postponing exterior
particles. Least action preserves the resulting lower bounds on
jump counts. For collection use just one target at a time. The
same estimates force \(W_y\ge2\delta L^2\) with probability tending
uniformly to one. The last exponential bound forces
\(K(y)>\delta L^2/g_y\) with the same uniform conclusion.
This proves (D4).

## 6. Identifying the density

By (D1) the mass outside \(B(0,R)\) is \(o_{\Pr}(n)\). Indeed
the open continuum ball of radius \(b\) has full limiting mass
and the total rescaled mass is one. Apply (D3) with \(a=R\)
and \(r=\epsilon R/2\). This proves the outer inclusion in (D5).
The inner one follows from (D4). Lattice volume comparison and then
\(\epsilon\downarrow0\) give \(|\mathcal V|/n\to1/\rho\).
Since there are \(n\) distinct terminal sleepers,
\(0<n/|\mathcal V|\le1\), proving the claimed \(L^p\) convergence.
For prescribed volume tolerances \(1\pm\delta\), choose
\(\epsilon\) with
\((1-\epsilon)^d>1-\delta\) and \((1+\epsilon)^d<1+\delta\).
This changes no probability limit.
