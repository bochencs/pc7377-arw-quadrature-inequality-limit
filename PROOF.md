# Interior local equilibrium and quadrature for activated random walk

Applies to PC-007377. The arguments use finite-graph comparisons from Issue #9698 (PC-13977). They give single-window convergence in the entire strictly active region, even for singular input measures. The statements below concern all-active initial particles with no initial sleepers.

Fix dimension \(d\ge1\), finite sleep rate \(\lambda>0\), and rate-one simple symmetric walks. Let \(\nu\) be the infinite-volume stationary sleeper law from wired cubes and \(\rho=\nu(\eta_0=1)=\zeta_c\in(0,1)\). The finite-graph algebra, killing-and-Poisson restoration comparison, wired limits, mixing, and identification \(\rho = \zeta_c \in (0,1)\) are proved self-containedly in [Supporting Restoration Supplement](SUPPORTING_RESTORE.md) §§1–6 (restating the finite algebra of [Issue #9698 (PC-13977)](https://github.com/OpenRSI-Foundation/physics-commons/issues/9698) and the point-drive convergence of [Issue #9749 (PC-10345)](https://github.com/OpenRSI-Foundation/physics-commons/issues/9749)). The identification of \(\rho\) with the point-source aggregate density \(\zeta_a\) in every dimension \(d\ge1\) is proved self-containedly in [Supporting Point-Source Density Identification](SUPPORTING_DENSITY.md).

## 1. Statement

Let \(L\to\infty\) and take any finite deterministic input \(\xi_L\) of nonnegative integer counts on \(\mathbb Z^d\). Assume weak convergence of finite measures, including convergence of the total mass,
\[
        \sigma_L=L^{-d}\sum_x\xi_L(x)\delta_{x/L}
                            \ \Longrightarrow\ \sigma .
\]
Write \(S_L\) for the full-space terminal sleeper field. For a bounded smooth open set \(U\), use the Dirichlet Green kernel \(G_U\) of \(-\Delta/(2d)\), with the kernel extended by zero outside \(U\). Write \(e_U(y)=\int G_U(y,x)\,dx\), the expected exit time of Brownian motion with generator \(\Delta/(2d)\). Define the open set
\[
 {\cal O}=\bigcup_U\left\{y\in U:
       \int G_U(y,x)\,d\sigma(x)>\rho e_U(y)\right\}.                \tag{1}
\]
The integral can be infinite. Openness follows from lower semicontinuity of the nonnegative Green kernel and continuity of \(e_U\) inside \(U\). We allow disconnected sets.

**Local theorem.** For every compact \(K\subset{\cal O}\) and fixed finite window \(B\subset\mathbb Z^d\),
\[
 \sup_{w/L\in K}\left\|{\cal L}\big((S_L(w+z))_{z\in B}\big)
                                     -\nu_B\right\|_{\rm TV}\to0.  \tag{2}
\]
The supremum of an empty family here is zero. For any deterministic sets \(I_L\) of distinct sites with \(I_L/L\subset K\) and \(|I_L|\to\infty\), the empirical frequency of each pattern on \(w+B\), \(w\in I_L\), converges in \(L^2\) to its \(\nu\) probability. There is no condition on the boundary or shape of \(I_L\).

**Macroscopic theorem.** If \(D\) is open, \(|D\setminus{\cal O}|=0\) and \(\rho|D|=\sigma(\mathbb R^d)<\infty\), then
\[
        L^{-d}\sum_x S_L(x)\delta_{x/L}
                 \ \Longrightarrow\ \rho\,\mathbf1_D\,dx           \tag{3}
\]
in probability. The integral against each bounded continuous function converges in \(L^2\), also for the field extended over cells of side \(1/L\).

In particular, take \(\xi_L(x)=\mathbf1_A(x/L)\) with \(A\) bounded open and \(|\partial A|=0\). Then \(D=\Omega=\{u>0\}\) for the obstacle solution \(u\) in [Supporting Obstacle Analysis](SUPPORTING_OBSTACLE.md), the unique finite-volume quadrature domain up to null sets. Here \(\Omega\subset{\cal O}\) pointwise. This answers the weak limit in PC-007377, under its finite-mass interpretation. For assertions at a specified moving site we use the positive set of the obstacle. Choosing an arbitrary open representative of the same volume class can add a point of zero obstacle height, as [Supporting Obstacle Analysis §6](SUPPORTING_OBSTACLE.md) illustrates.

## 2. One killed Green comparison at a moving target

It suffices to consider \(w=w_L\), \(w/L\to y\in{\cal O}\). Fix one smooth \(U\) witnessing (1) at \(y\). Put \(V_L=\{x:x/L\in U\}\). Kill the simple random walk on first exit from \(V_L\). Denote by \(g_L(v,w)\) its expected number of visits to \(w\) starting from \(v\), including time zero. Set it to zero outside the domain. The following bounds have the normalization needed here:
\[
 \begin{split}
 \sup_v g_L(v,w)&=g_L(w,w)\le C_U L,\\
 L^{-2}\sum_v g_L(v,w)&\longrightarrow e_U(y),\\
 \liminf L^{-2}\sum_v \xi_L(v) g_L(v,w)
                     &\ge \int G_U(y,x)\,d\sigma(x).              \tag{4}
 \end{split}
\]
The first bound follows by the first hit decomposition and projecting onto one coordinate in an enclosing interval of length \(O(L)\). Its one-dimensional Green diagonal is \(O(L)\) by gambler's ruin, with factor \(d\) for holds. Symmetry identifies the second sum with the expected exit time from \(w\). The invariance principle gives convergence of the rescaled exit time since a smooth boundary is regular for the exterior. For uniform integrability, the first coordinate gives a uniform mean exit bound \(C L^2\) from every starting point. Applying the Markov property at intervals of length \(\lceil2CL^2\rceil\) gives a geometric tail.

For the third bound we need a lower estimate allowing atoms and arbitrarily concentrated approximations. Make the walk lazy by holding with probability \(1/2\). Its killed Green function is \(2g_L\). Fix \(t>0\), \(v_L/L\to x\in U\), and let \(m=\lfloor tL^2\rfloor\). For its killed transition matrix \(P_{L,\mathrm{lazy}}\),
\[
 \liminf L^d P_{L,\mathrm{lazy}}^m(v_L,w_L)
                        \ge p^U_t(x,y)
\]
where \(p^U\) is the killed heat kernel with generator \(\Delta/(4d)\). Indeed the free lattice probabilities have the corresponding pointwise local limit, and conditional on the two endpoints the interpolated paths converge to the Brownian bridge. To see bridge convergence on each initial fraction \(a<1\), weight the free path by the ratio of the remaining-step free probability to the full-step free probability. The aperiodic local central limit theorem gives a uniform bound depending on \(a,t,x,y\), and convergence on compact scaled positions to the Gaussian density ratio. This gives convergence on the initial fraction by the ordinary invariance principle. Reversal controls the final fraction, giving tightness on the whole interval. The event that the entire path lies in the open set \(U\) is open in the uniform topology. Its occurrence ensures survival at all lattice times. The Brownian bridge survival probability multiplied by the free Gaussian density gives the indicated Dirichlet kernel. This last identity follows by conditioning at the first exit and subtracting the paths that exit before \(t\).

Integrate the nonnegative transition probabilities in \(t\) and apply Fatou. The factor of two for the lazy Green function cancels the Brownian time change. Thus
\[
       \liminf L^{d-2}g_L(v_L,w_L)\ge G_U(y,x).
\]
This also holds for coincident limiting endpoints, and for \(x\notin U\) the lower bound is zero. For nonzero limiting mass, couple the normalized measures \(\sigma_L/\|\sigma_L\|\) to their normalized limit with almost sure convergence of the sampled positions. Fatou again gives the third estimate of (4). The case of zero limiting mass has a trivial lower bound.

## 3. Collecting particles without toppling the target

Use the input restricted to \(V_L\). Set aside all \(\xi_L(w)\) particles there, collect every further arrival at \(w\), and stabilize the remaining sites with killing on exit. Let \(K_L\) count all collected particles including the initial ones. Let \(S'\) be the set of terminal sleepers away from the target. We claim
\[
                          K_L\to\infty\quad\text{in probability}.   \tag{5}
\]
Give each label an independent free trajectory, revealing a step only at a jump and using independent sleep coins. Select labels by a rule using only past observations. The stopped experiment has the required stack law. Conditional on any finite stopped history the unused suffixes are independent free walks from the stopped locations. These experiments terminate almost surely by the finite absorbing construction of [Supporting Restoration Supplement §1](SUPPORTING_RESTORE.md) (see also [Issue #9698 (PC-13977) §1](https://github.com/OpenRSI-Foundation/physics-commons/issues/9698)).

Let \(Y\) count visits to \(w\) on all full free paths before exit from \(V_L\). Let \(Z\) and \(W\) count such visits in the unused suffixes of sleepers and collected particles respectively, including their suffix starting locations. Then
\[
 Y=Z+W,\qquad EY=\sum_v \xi_L(v) g_L(v,w),\qquad
 E[Z\mid{\cal H}]=\sum_{v\in S'}g_L(v,w),\qquad
 E[W\mid{\cal H}]=K_L g_L(w,w),                                    \tag{6}
\]
where \({\cal H}\) denotes the entire stopped history. There is no departure from the target in this experiment.

A free path starting at \(v\) has second moment of its visit count at most \(2g_L(w,w)g_L(v,w)\), by summing pairs of visits in time order. Thus \({\rm Var}\,Y\le C L\,EY\). Choose \(\delta>0\) so the right hand side of the last line in (4) exceeds \(\rho e_U(y)+4\delta\). With probability tending to one, \(Y/L^2\ge\rho e_U(y)+2\delta\). Indeed the mean eventually exceeds \(L^2(\rho e_U(y)+3\delta)\), and Chebyshev's inequality for a fixed relative deviation applies even if \(EY/L^2\) diverges.

The conditional variance of \(Z\) is at most \(CL\sum_v g_L(v,w)=O(L^3)\). The law of \(S'\) is stochastically bounded above by \(\nu\) on \(V_L\). This follows from killing at \(w\) and at the outside, adding a particle at every site, and using the finite-volume stationary comparison. For a field \(f\) of law \(\nu\), the random sum
\[
                    L^{-2}\sum_v g_L(v,w) f(v)
\]
converges to \(\rho e_U(y)\) in \(L^2\). Its weights are nonnegative, have bounded sum and have maximum \(O(L^{-1})\). In the variance the pairs at distance at most a fixed \(r\) have total weight \(O_r(L^{-1})\), and the remaining covariances are uniformly small for large \(r\) by mixing. The comparison and the variance bound imply \(Z/L^2\le\rho e_U(y)+\delta\) with probability tending to one. Therefore \(W\ge\delta L^2\) with probability tending to one. For fixed \(M\),
\[
     \Pr(K_L\le M,\ W\ge\delta L^2)
                         \le MC_U/(\delta L)
\]
by conditioning in (6), which proves (5).


## 4. From collection to a local law

Compare with the ordinary killed process on \(V_L\), before passing to full space. Its restriction to any window is dominated by \(\nu\). For the opposite bound, any subsequence has a further subsequence on which \(\xi_L(w)\to\infty\) or those counts stay bounded. In the first case discard all other input and kill on leaving the cube \(w+Q_m\) for fixed \(m\), with \(Q_m=[-m,m]^d\cap\mathbb Z^d\). This operation decreases the terminal law. The point drive in this fixed cube tends to the stationary law \(\pi_{Q_m}\) by [Supporting Restoration Supplement §5](SUPPORTING_RESTORE.md) (see also [Issue #9749 (PC-10345)](https://github.com/OpenRSI-Foundation/physics-commons/issues/9749)). Letting \(m\to\infty\) gives the claim.

In the bounded case \(K'_L=K_L-\xi_L(w)\to\infty\) in probability. Apply the killing and Poisson restoration comparison [Supporting Restoration Supplement §§3–4, (R7)–(R10)](SUPPORTING_RESTORE.md) to all directed jump options into \(w\). Denote by \(F(\theta,t)\) the law obtained by restoring those options with probability \(\theta\) and adding independently \(\operatorname{Poisson}(t)\) active particles at \(w\). For \(0<\theta_0<\theta_1<1\), \(T>0\), put \(a=T/(\theta_1-\theta_0)\). If \(H\) is increasing with values in \([0,1]\), the comparison gives
\[
 E_{1,0}H\ge E_{\theta_0,T}H
           -T\,\Pr\!\left\{\mathrm{Bin}(K'_L,1-\theta_1)<a\right\}. \tag{7}
\]
Here monotone restoration first bounds \(E_{1,0}H\) below by \(E_{\theta_1,0}H\). To justify the uniform bound on the error integral, replay the outside stabilization of §3 before processing any particle at \(w\), including those there initially or by Poisson addition. This is legal since in the replay no particle leaves \(w\). The initial \(K'_L\) incoming options are thinned by independent marks. The total number of kills on designated options is at least the number of those initial marks greater than \(\theta_1\) along the entire comparison interval. This proves (7) for the general input, with the probability computed by first drawing \(K'_L\).

For fixed parameters the error tends to zero. Discard the entire original input on the right of (7) and kill on leaving \(w+Q_m\), which decreases the expectation. After translation the resulting lower bound is independent of \(L\) for \(B\subset Q_m\) and \(L\) large. Take \(L\to\infty\), then \(\theta_0\uparrow1\) with \(\theta_1=(1+\theta_0)/2\). Finite-graph continuity and bounded convergence in the Poisson count give the ordinary point drive. Take \(T\to\infty\) and then \(m\to\infty\) as in the first case. Thus all increasing tests on \(w+B\) converge to their \(\nu\) expectations. The full-space terminal law lies between the killed and stationary limits. Inclusion-exclusion gives (2) along the given sequence. Compactness proves uniformity on \(K\).

For any \(I_L\) as in §1, couple \(S_L\) below a field with law \(\nu\) on the union of the windows. The expected fraction of windows with a discrepancy is at most the sum, over \(z\in B\), of the maximal deficits of the corresponding single-site probabilities. This tends to zero by (2), and the fraction is bounded by one. For the \(\nu\) field, mixing gives the law of large numbers in \(L^2\) for these pattern frequencies. At most \(|I_L|(2r+1)^d\) pairs of centers have sup distance at most \(r\). All remaining covariances become uniformly small as \(r\) increases. This proves the empirical assertion.

## 5. Recovering the measure and identifying examples

Cover \(D\cap{\cal O}\) up to arbitrarily small volume by a finite disjoint family of half-open cubes with closures contained there. For example, use dyadic cubes of a common sufficiently fine mesh inside a large bounded region. Each cube's mass converges in \(L^2\) by the single-site empirical assertion and lattice counting. The full terminal mass is the total input mass almost surely. Thus the mass left outside these cubes converges in \(L^2\) to the arbitrarily small residual. Uniform continuity of a bounded continuous test on a bounded neighborhood of the cubes allows approximation by step functions with arbitrarily small error there, also when cell averages replace the value at a site. The residual contributes at most its mass times the sup norm. This proves (3) and its \(L^2\) version. The random-measure statement follows, for example, by the bounded-Lipschitz metric and the same finite partition.

For a filled region, Riemann sums give \(\sigma=\mathbf1_A\,dx\). From [Supporting Obstacle Analysis](SUPPORTING_OBSTACLE.md) we have \(u\) continuous, positive precisely on \(\Omega\), zero on its complement, and \(-\Delta u/(2d)=\mathbf1_A-\rho\) in \(\Omega\). Fix \(y\in\Omega\). On increasing smooth \(U\Subset\Omega\) exhausting \(\Omega\),
\[
    \int_U G_U(y,x)(\mathbf1_A(x)-\rho)\,dx
                              =u(y)-E_y u(X_{\tau_U}).
\]
This is the Dirichlet representation on \(U\), obtained also by mollifying the equation and passing to the limit against the integrable Green kernel. The last expectation tends to zero since \(u\) is continuous with compact support and vanishes on \(\partial\Omega\). Indeed every positive level set bounded away from zero is eventually contained in \(U\). This proves the strict witness in (1). The mass identity follows from the same obstacle theorem. The empty input is immediate.

For a single atom of mass one at zero take \(D=B(0,R)\) of volume \(1/\rho\). Inside \(D\), \(G_D(y,0)-\rho e_D(y)>0\). At radius \(0<r<R\) its derivative is \(2\rho r-2r^{1-d}/\omega_d<0\), where \(\omega_d\) is the unit ball volume. The function vanishes at \(R\), and the value at zero is obtained by its inward limit. Thus (1) holds with \(U=D\). With \(L=n^{1/d}\), (3) gives the mass estimate for a point drive without any prior shape input. In every dimension \(d\ge1\), the self-contained local sleeper-density and outer-boundary bounds (D2)–(D3) together with the inner-radius jump estimate (D4) in [Supporting Point-Source Density Identification](SUPPORTING_DENSITY.md) yield the shape containment \(B(0,(1-\epsilon)R)\subset\mathcal V\subset B(0,(1+\epsilon)R)\) with probability tending to one and \(n/|\mathcal V|\to\rho\) in probability and in every finite \(L^p\) (D5) (a quantitative higher-dimensional shape theorem was also given in [PC-7374, Issue #5294](https://github.com/OpenRSI-Foundation/physics-commons/issues/5294), though we do not rely on it here). This identifies \(\rho = \zeta_a\) with the point-source density used for the filled region.

In dimension one the visited set is an interval containing zero. For either endpoint, an overshoot beyond \((R+\epsilon)L\) forces a visit to the corresponding deterministic site at distance \(\lfloor (R+\epsilon)L\rfloor\) from zero. The ball there of radius \(\epsilon L/3\) has \(o_{\Pr}(L)\) sleepers by (3), whereas a hit with so few sleepers has vanishing probability by the source-free local sleeper estimate (D2) in [Supporting Point-Source Density Identification](SUPPORTING_DENSITY.md). Both inner intervals of fixed positive length just inside \(\pm R\) contain sleepers with probability tending to one by (3). This proves the endpoint and density statements for \(d=1\) as well.

## 6. A criterion allowing critical plateaus

Suppose \(\sigma\) is concentrated on an open set \(D\) of finite volume with \(\rho |D|=\|\sigma\|\). Assume
\[
     \int_D v\,d\sigma\ \ge\ \rho\int_D v\,dx
\]
for the bounded nonnegative superharmonic tests on \(D\). Then (3) applies for arbitrary finite measures, with no density assumptions.

Indeed the capped Dirichlet Green kernels \(G_D(y,\cdot)\wedge M\) are allowed tests. Monotone convergence proves \(G_D\sigma\ge\rho e_D\). All expected lifetimes are bounded uniformly. At a sufficiently large fixed time the free probability of being in \(D\) is at most \(C_dt^{-d/2}|D|<1/2\), and iteration bounds the tail. For any \(\eta>0\), add deterministic active particles with rescaled measure tending weakly to \(\eta\mathbf1_D\,dx\). Such approximations follow by approximating the measure with finitely many atoms, rounding positions to the mesh and masses to multiples of \(L^{-d}\), and taking a diagonal sequence. In the augmented limit the Green excess in \(D\) is at least \(\eta e_D>0\). Smooth inner exhaustion gives a witness in (1) at every point of \(D\).

For a bounded finite union \(Q\) of boxes compactly contained in \(D\), §4 gives convergence of the augmented terminal mass there to \(\rho|Q|\) in \(L^2\). Couple the two terminal laws in increasing order on that finite set of lattice sites. The expected difference of their scaled masses on this set is at most the full added mass. Indeed the expectations of the differences are nonnegative at every site, and over all sites their sum is the added mass by conservation. Take \(L\to\infty\) and then \(\eta\downarrow0\) to get convergence in \(L^1\) for the original input. The masses are uniformly bounded, so convergence also holds in \(L^2\). The partition argument of §5 completes the proof.

This comparison works for patterned windows too, after averaging over a macroscopic set of centers in \(Q\), since each discrepancy affects at most \(|B|\) windows. It makes no claim at a specific contact point of zero excess. For example, finitely many atoms each centered in its own ball of volume equal to its mass divided by \(\rho\), with disjoint balls, satisfy the criterion by the superharmonic mean inequality. The extension to arbitrary deterministic finite-measure inputs with no assumed quadrature inequality is proved self-containedly in [Supporting Restoration Supplement §7, (R14)–(R17)](SUPPORTING_RESTORE.md).

## 7. Scope and overlap

[Issue #7556](https://github.com/OpenRSI-Foundation/physics-commons/issues/7556) already claims the filled-region limit, giving a quantitative argument on the line and referring to results in higher dimensions. The same card now lists a B. The contribution here is the local theorem at every moving strictly active target, including singular and distributed approximating inputs, the empirical pattern statement on arbitrary growing sets, and a common argument for all dimensions. The proof establishes convergence in probability for the macroscopic field. It makes no assertion of almost sure convergence along an arbitrary joint coupling of the inputs and stacks.

