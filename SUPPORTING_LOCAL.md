# Local equilibration at every interior point by restoring killed jumps

Keep \(V,D,R,\epsilon,n,\rho\) as in the inner-radius filling estimate. Let \(\eta_n\) be the final sleeper field with all \(n\) particles initially active at zero. We allow either the full lattice or killing on exit from \(V\), with vacant sites outside \(V\) for the latter. For every finite \(B\subset\mathbb Z^d\),
\[
 \sup_{w\in D}
 \left\|\mathcal L((\eta_n(w+x))_{x\in B})-\nu_B\right\|_{\rm TV}
                 \longrightarrow0.                                \tag{1}
\]
This extends the range of [Issue #9749 (PC-10345)](https://github.com/OpenRSI-Foundation/physics-commons/issues/9749) to the full interior with any fixed relative margin. The argument uses only the one-target collection assertion of INNER (1), with no rate required. We first prove a finite comparison.

## 1. Killing and Poisson addition at a common site

On a finite graph as in [Issue #9698 (PC-13977)](https://github.com/OpenRSI-Foundation/physics-commons/issues/9698), designate a group of jump options all originally leading to one vertex \(w\). At these options let the particle reach \(w\) with probability \(\theta\) and be killed otherwise. Use an arbitrary fixed finite active input and add an independent \({\rm Poisson}(t)\) number of active particles at \(w\). Denote the terminal law by \(F(\theta,t)\), the number killed by the designated options by \(N\), and the final sleeper set by \(S\). For the following formulas \(x_w\) is the ordinary unmarked addition operator on the graph with parameter \(\theta\).

**An increasing weight on kills.** For every nonnegative nondecreasing function \(h\) of at most linear growth, the vector
\[
                     E_{\theta,t}[h(N)e_S]
\]
belongs to the cone in PROOF (4). To verify this, fix the extra particle count and give these kills a variable \(z\). Write \(p(z)=\sum_m p_m z^m\) for the joint generating vector of \((N,S)\). For each \(j\), write \(M_j(z)=\sum_l M_{j,l}z^l\) in PROOF (3). All \(M_{j,l}\) are nonnegative by their restricted-path interpretation. Each coefficient \(r_{j,k}\) of \(D_j(z)p(z)\) is nonnegative since it counts trajectories never visiting \(j\). Consequently
\[
 \begin{split}
 D_j(1)\sum_m h(m)p_m
    &=\sum_k h(k)r_{j,k}\\
    &\quad+t_j\sum_{l,m}\big(h(l+m)-h(m)\big)
                           M_{j,l}\Pi_{j1} p_m\ \ge0 .             \tag{2}
 \end{split}
\]
Here \(t_j\) denotes the local jump-to-sleep ratio as in PROOF. These sums are finite since kills consume particles. Averaging over the Poisson count preserves all inequalities. Thus \((x_w-I)E_{\theta,t}[h(N)e_S]\) pairs nonnegatively with every increasing test by PROOF §3.

For \(0<\theta<1\), the following identities hold, with a right derivative at \(t=0\).
\[
 \partial_\theta F=\frac{1}{1-\theta}(x_w-I)E_{\theta,t}[N e_S],
 \qquad
 \partial_t F=(x_w-I)F.                                           \tag{3}
\]
The first follows by summing the single-option derivatives in PROOF (8). Each option has the same return site, and the individual kill counts sum to \(N\). The derivative in the Poisson parameter follows by differentiating its series and using commutation of active additions. With \(q\) fixed original particles and \(j\) extra ones, the first derivative has norm at most \(2(q+j)/(1-\theta)\). The Poisson sums and their derivatives therefore converge uniformly on compact subsets with \(\theta<1\) and bounded \(t\).

Take \(0<\theta_0<\theta_1<1,\ T>0\), put \(a=T/(\theta_1-\theta_0)\) and \(t(\theta)=a(\theta_1-\theta)\). For every increasing test \(0\le H\le1\),
\[
 \langle H,F(\theta_1,0)\rangle
  \ \ge\ \langle H,F(\theta_0,T)\rangle
           -T\sup_{\theta_0\le\theta\le\theta_1}
                                \Pr_{\theta,t(\theta)}\{N<a\}.     \tag{4}
\]
Indeed the derivative along this curve equals
\[
 (x_w-I) E_{\theta,t(\theta)}
     \left[\left(\frac{N}{1-\theta}-a\right)e_S\right].
\]
The positive part of the scalar weight is nondecreasing in \(N\), so its contribution pairs nonnegatively by (2). The negative part costs at most \(a\Pr\{N<a\}\), because one addition changes an expectation of \(H\) by at most one in absolute value. Integration gives (4). This comparison uses purely active inputs throughout. It does not assume that adding a particle to an arbitrary initial sleeper configuration increases its terminal law.

## 2. A moving window

Use (4) on \(V\) with all directed options leading to \(w\) designated. First take \(w\ne0\). In the experiment where all those options kill and no particles are added at \(w\), their kill count has exactly the law of \(K(w)\) from INNER. Attach independent uniform variables to those instructions without exposing them in this experiment. In the \((\theta,t)\) experiment replay this entire stabilization, keeping the extra particles and all arrivals at \(w\) unprocessed. All used instructions are legal, as the counts outside \(w\) evolve identically. Thus the final \(N\) counts at least the kills among the \(K(w)\) initial encounters. Given the original run, their number has distribution \({\rm Binomial}(K(w),1-\theta)\).

For fixed \(\theta_0,\theta_1,T\), the error in (4) therefore tends to zero uniformly over \(w\in D\setminus\{0\}\), by INNER (1) and \(1-\theta\ge1-\theta_1>0\). The original wired law dominates \(F(\theta_1,0)\) by edge restoration. The latter law dominates the law \(F(\theta_0,T)\) up to the error of (4) for each increasing test.

For a lower bound on \(F(\theta_0,T)\), discard all particles at zero, restrict to \(w+Q_m\), \(Q_m=[-m,m]^d\cap\mathbb Z^d\), and kill on leaving it. For fixed \(m\) this cube lies in \(V\) for all such \(w\) once \(n\) is large. These changes decrease the law by PROOF §§3–5. The resulting law translated back to \(Q_m\) is independent of \(w\) and \(n\), with an initial \({\rm Poisson}(T)\) at its center and incoming options to its center restored with probability \(\theta_0\).

First let \(n\to\infty\) for each fixed choice. Next let \(\theta_0\uparrow1\) with \(\theta_1=(1+\theta_0)/2\). The finite-cube law converges to the fully restored one by PROOF §4 and bounded convergence over the initial count. Let \(T\to\infty\). The point drive on this cube converges to \(\pi_{Q_m}\) by [Issue #9749 (PC-10345, Appendix)](https://github.com/OpenRSI-Foundation/physics-commons/issues/9749) §2, since the Poisson count tends to infinity in probability. Finally let \(m\to\infty\). This gives \(\nu_B\) as a uniform lower limit against every increasing test on \(w+B\). At \(w=0\) the same conclusion follows immediately by restricting the original drive of \(n\) particles to \(Q_m\) and taking \(n\to\infty\), then \(m\to\infty\).

Both the wired and full-space laws are dominated on each window by \(\nu\). The full-space law dominates the wired law. The resulting bounds give (1), e.g. by inclusion-exclusion over the finitely many all-occupied subpatterns.

## 3. Interior mass and the shape theorem

Let \(A_n\subset D\) be deterministic with \(|A_n|\to\infty\). Couple the final sleeper field on \(A_n\) below a field \(f\) of law \(\nu\). The expected fraction of differing sites tends to zero by the uniform single-site case of (1). The fraction of occupied sites of \(f\) in \(A_n\) converges to \(\rho\) in \(L^2\) by mixing, as in LIMITS §1. Hence the empirical sleeper fraction in \(A_n\) converges to \(\rho\) in \(L^2\) as well.

In full space, the total sleeper mass is \(n\). The mass of \(D\) divided by \(n\) tends in probability to \((1-\epsilon)^d\) by lattice volume comparison. Taking arbitrarily small fixed \(\epsilon>0\) shows that the mass outside the radius \(R\) ball is \(o_{\Pr}(n)\). Thus the outer-boundary estimate (4) yields the upper radius \((1+\epsilon)R\) with probability tending to one. INNER gives the lower radius \((1-\epsilon)R\) with the same limiting probability. For volume tolerances \(1\pm\delta\) choose \(\epsilon>0\) strictly smaller than both \(1-(1-\delta)^{1/d}\) and \((1+\delta)^{1/d}-1\). This proves the point-source statement of PC-007374 and PC-001137 with \(\zeta_a=\rho=\zeta_c\). The stationary assertion of PC-001137 follows from LIMITS §§1 and 4. These are mathematical arguments on paper. They do not certify the Lean checker for PC-001137.
