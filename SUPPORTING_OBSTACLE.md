# The quadrature domain for a bounded source

This is the deterministic part of PC-007377. Let \(d\ge1\), \(0<\rho<1\), and let \(A\subset\mathbb R^d\) be bounded and open. No boundary regularity is needed in this part. Normalize the positive Laplacian by
\[
                        L=-\frac{1}{2d}\Delta .
\]
There is a nonnegative compactly supported \(C^1\) function \(u\) such that, with \(\Omega=\{u>0\}\),
\[
 A\subset\Omega,\qquad Lu=\mathbf1_A-\rho\mathbf1_\Omega
                    \quad\text{in distributions on }\mathbb R^d.    \tag{1}
\]
The function \(u\) is unique. The bounded open set \(\Omega\) satisfies
\[
 |\Omega|=|A|/\rho,\qquad
        \int_A v\,dx\ \ge\ \rho\int_\Omega v\,dx                    \tag{2}
\]
for every integrable superharmonic function \(v\) on \(\Omega\), including signed functions unbounded at its boundary. Any open set of finite volume containing \(A\) up to a null set and satisfying the same quadrature inequality is bounded and agrees with \(\Omega\) up to a null set. The positive set in (1) fixes a pointwise representative.

We use the finite-volume convention in [Issue #7556](https://github.com/OpenRSI-Foundation/physics-commons/issues/7556). It is necessary for uniqueness under the test class in [Conjecture 6 of arXiv:2306.01698](https://arxiv.org/abs/2306.01698). Indeed the whole space admits only the zero integrable superharmonic function up to null sets. For each radius the spherical mean inequality integrates to equality by translation invariance, so the function is distributionally harmonic by taking the small-radius limit. The mean-value formula on expanding balls then gives zero. Thus allowing infinite volume would admit the whole space as well. In the scaling-limit question the proposed finite measure already requires a finite-volume support.

## 1. A radial comparison and construction

Choose \(a>0\) with \(A\subset B(0,a)\), write \(b=a\rho^{-1/d}\), and take a larger ball \(D=B(0,2b)\). For \(r=|x|<b\) define
\[
 W(x)=2\int_r^b s^{1-d}\big(\min(s,a)^d-\rho s^d\big)\,ds,
 \qquad W(x)=0\quad(r\ge b).
\]
The integrand is nonnegative. The radial derivative is continuous and vanishes at \(0,b\). Differentiating \(r^{d-1}W'(r)\) gives
\[
                    LW=\mathbf1_{B(0,a)}-\rho\mathbf1_{B(0,b)}
\]
with no surface term at \(a\) or \(b\).

For \(\delta>0\) put \(h_\delta(s)=\min(1,\max(0,s/\delta))\) and \(H_\delta(s)=\int_0^s h_\delta(t)\,dt\). Minimize over \(H^1_0(D)\) the functional
\[
      \int_D\left(\frac{|\nabla v|^2}{4d}
                      -\mathbf1_A v+\rho H_\delta(v)\right)dx .
\]
It is bounded below and coercive by Poincaré's inequality. Convexity of \(H_\delta\) and the parallelogram identity bound the squared gradient norm of the difference of two competitors, divided by \(16d\), by the average of their energies minus the energy of their midpoint. Hence a minimizing sequence is Cauchy. The functional is continuous in this norm since \(H_\delta\) is 1-Lipschitz. The unique minimizer satisfies
\[
                         Lu_\delta=\mathbf1_A-\rho h_\delta(u_\delta).
\]
Testing with the negative part gives \(u_\delta\ge0\). On \(\{u_\delta>W+\delta\}\) the absorption equals \(\rho\), so \(L(u_\delta-W)\le0\) there. Testing the difference with \((u_\delta-W-\delta)_+\in H^1_0(D)\) proves \(u_\delta\le W+\delta\). Also \(u_{\delta'}\le u_\delta\) when \(0<\delta'<\delta\). Indeed on \(\{u_{\delta'}>u_\delta\}\) we have \(h_{\delta'}(u_{\delta'})\ge h_\delta(u_\delta)\), and the same positive-part test applies.

Take \(\delta=1/k\downarrow0\). The decreasing limit \(u\) exists almost everywhere and in \(L^2(D)\) by domination. Pass to a weak \(L^2(D)\) subsequential limit \(h\) of \(h_\delta(u_\delta)\). Then \(0\le h\le1\), and \(h=1\) almost everywhere on \(\{u>0\}\) by bounded convergence there. In distributions on \(D\),
\[
              0\le u\le W,\qquad Lu=g=\mathbf1_A-\rho h.            \tag{3}
\]
The function \(u\) vanishes in a neighborhood of \(\partial D\), so extending \(u,g\) by zero gives the same equation on all of \(\mathbb R^d\).

## 2. A gradient estimate and the contact set

Let \(\omega_d\) be the volume of the unit ball. A fundamental solution \(LF=\delta_0\) is
\[
 F(z)=
 \begin{cases}
   -|z|,&d=1,\\
   -(2/\pi)\log |z|,&d=2,\\
   2|z|^{2-d}/((d-2)\omega_d),&d\ge3 .
 \end{cases}
\]
This follows by the radial flux through a sphere, or the derivative jump in one dimension. Both \(F\) and its weak gradient are locally integrable. Thus \(F*g\) is \(C^1\) for bounded compactly supported \(g\), by continuity of translations in local \(L^1\). The difference \(u-F*g\) is distributionally harmonic and has a smooth harmonic representative. This last fact also follows by mollifying and applying the mean-value formula with a fixed smooth radial averaging kernel on each smaller ball. Use the resulting \(C^1\) representative of \(u\). The bounds in (3) hold everywhere.

If \(x\in A\), take a ball \(B(x,r)\) compactly in \(A\). There \(Lu\ge1-\rho\). Comparison with \((1-\rho)(r^2-|\,\cdot-x|^2)\) gives \(u(x)\ge(1-\rho)r^2>0\), by testing the positive part of the barrier minus \(u\). Thus \(A\subset\Omega\).

We next prove
\[
                             |\nabla u|^2\le C_d u.                \tag{4}
\]
For a ball \(B(x,r)\), put
\[
 p(y)=\int_{B(x,r)} r^{2-d} F((y-z)/r)\,g(z)\,dz .
\]
This normalization also removes the additive logarithm of \(r\) in dimension two. On the ball \(Lp=g\), \(|p|\le C_d r^2\) and \(|\nabla p|\le C_d r\), by scaling and \(|g|\le1\). Therefore \(H=u-p+C_dr^2\) is a nonnegative harmonic function there for a suitable constant. Differentiating its ball average at the center and applying the sphere mean formula gives \(|\nabla H(x)|\le 2d H(x)/r\), using radius \(r/2\). Hence
\[
                     |\nabla u(x)|\le C_d\big(r+u(x)/r\big).
\]
Take \(r=\sqrt{u(x)}\) for \(u(x)>0\). At a zero the gradient vanishes by nonnegativity. This proves (4).

Choose smooth nondecreasing functions \(\phi_\delta\) which vanish on \((-\infty,\delta]\), with \(0\le\phi_\delta'\le1\), \(\phi_\delta'=1\) on \([2\delta,\infty)\), and \(|\phi_\delta''|\le C/\delta\). Put \(q_\delta=\phi_\delta(u)\). It is nonnegative with compact support in \(\Omega\), and
\[
 L q_\delta
       =\phi_\delta'(u)\,g
            -\frac{1}{2d}\phi_\delta''(u)|\nabla u|^2.              \tag{5}
\]
For example, test (3) against \(\phi_\delta'(u)\) times a smooth compactly supported function. The second term in (5) is bounded uniformly by (4) and is supported where \(\delta\le u\le2\delta\). It converges pointwise to zero. Thus \(Lq_\delta\) is uniformly bounded and tends almost everywhere to \(\mathbf1_\Omega g\). Since \(q_\delta\to u\) uniformly, the same distributional limit equals \(g\). This proves \(g=0\) almost everywhere on the contact set. Together with (3) and \(A\subset\Omega\) this gives (1). Integrating (1) against a smooth cutoff identically one near the support yields the mass identity of (2).

## 3. Signed superharmonic tests

For an integrable superharmonic \(v\) on \(\Omega\), \(Lv\) is a positive distribution there. Indeed multiply the spherical mean inequality by a nonnegative smooth compactly supported test, transfer the average to the test by symmetry, divide by the squared radius, and pass to zero. The Taylor limit on the test is \(L\).

Fix \(\delta>0\) and convolve \(q_\delta\) with a nonnegative smooth approximate identity supported in a sufficiently small ball. The result is a nonnegative test supported compactly in \(\Omega\). Pairing with \(Lv\) and transferring \(L\) gives a nonnegative integral against \(v\). The mollified \(Lq_\delta\) converge almost everywhere to \(Lq_\delta\) and are bounded by its essential supremum. Dominated convergence gives
\[
                       \int_\Omega v Lq_\delta\,dx\ge0.
\]
By the uniform bound in (5), another application of dominated convergence against \(|v|\) proves \(\int_\Omega v g\,dx\ge0\), exactly (2). This argument requires neither boundary values of \(v\) nor any assumption about the measure of \(\partial\Omega\).

## 4. Uniqueness among finite-volume competitors

Suppose \(E\) is open of finite volume, contains \(A\) up to a null set, and satisfies (2) with \(E\) in place of \(\Omega\). The tests \(1,-1\) give \(\rho|E|=|A|\). Set \(f=\mathbf1_A-\rho\mathbf1_E\). To allow unbounded \(E\), choose \(z_0\notin E\) and put
\[
              U(x)=\int_{\mathbb R^d}
                   [F(x-y)-F(z_0-y)] f(y)\,dy .                    \tag{6}
\]
For fixed \(x\) the kernel difference is bounded at infinity, including in dimensions one and two. The singularities are locally integrable. Indeed \(U\) is globally Lipschitz. The integral of \(|\nabla F(x-y)|\,|f(y)|\) is bounded uniformly in \(x\) by \(C_d(\|f\|_\infty+\|f\|_1)\), splitting at distance one. Integration along segments and Fubini give the claim, ignoring the null set on the segment for \(d\ge2\). In dimension one \(F\) is Lipschitz directly. We have \(LU=f\) distributionally by testing (6) on compact sets.

For fixed \(x\), the kernel difference as a function of \(y\) is integrable and superharmonic on \(E\), since \(z_0\) lies outside. If finite-valued tests are desired, mollify the first kernel with a smooth radial probability supported in a small ball. This leaves it unchanged away from the pole's neighborhood by harmonicity and gives local \(L^1\) convergence there. The inequality implies \(U(x)\ge0\). For \(x\notin E\) the difference and its negative are harmonic on \(E\), so \(U(x)=0\).

In fact \(E\) is bounded. Otherwise choose \(x\in E\) with \(|x|\) arbitrarily large and take \(r=|x|/2\) so that \(B(x,r)\) misses \(A\). The function
\[
                           U(y)-\rho|y-x|^2
\]
is harmonic on \(E\cap B(x,r)\) and continuous on its closure. On the part of the boundary outside \(E\) it is strictly negative since \(x\in E\). On the sphere it is negative for all sufficiently large \(|x|\), by the linear growth bound on \(U\). This contradicts the maximum principle at \(x\), where its value is nonnegative.

Now \(U,u\) are compactly supported \(H^1\) functions. Their equations imply
\[
 \frac1{2d}\int_{\mathbb R^d}|\nabla(U-u)|^2\,dx
      =-\rho\int_{\mathbb R^d}(\mathbf1_E-\mathbf1_\Omega)(U-u)\,dx
      \le0 .
\]
Indeed \(U\) is nonnegative and zero off \(E\), and \(u\) is nonnegative and zero off \(\Omega\). Hence \(U=u\), and their equations give \(\mathbf1_E=\mathbf1_\Omega\) almost everywhere. Also \(\Omega\subset E\) pointwise. The same energy comparison between any two nonnegative compactly supported solutions of (1) proves uniqueness of \(u\).

## 5. The boundary under the assumption of PC-007377

If \(|\partial A|=0\), then \(|\partial\Omega|=0\). Indeed (4) implies that \(\sqrt u\) is globally Lipschitz with a dimension-dependent constant \(M\), by first applying the gradient bound to \(\sqrt{u+\delta}\) and then letting \(\delta\downarrow0\).

For \(y\in\partial\Omega\setminus\overline A\), choose \(0<r<\operatorname{dist}(y,A)\) and \(x\in\Omega\cap B(y,r/4)\). The function
\[
                         z\longmapsto u(z)-\rho|z-x|^2
\]
is harmonic in \(\Omega\cap B(x,r/2)\). Its value at \(x\) is positive, whereas it is nonpositive on \(\partial\Omega\). By the maximum principle there is \(z\) on the sphere of radius \(r/2\) about \(x\) with \(u(z)\ge\rho r^2/4\). Thus \(B(z,cr)\subset\Omega\cap B(y,r)\) for \(c=\min(1/4,\sqrt\rho/(4M))\), taking \(M\ge1\). In particular \(y\) is not a density point of the boundary. By the Lebesgue density theorem these boundary points form a null set. The remaining part of \(\partial\Omega\) is contained in \(\partial A\) since \(A\subset\Omega\).

## 6. Two open representatives can differ at the origin

This matters for pointwise statements such as [Conjecture 7 of arXiv:2306.01698](https://arxiv.org/abs/2306.01698). Fix \(0<\rho<1\) in any dimension. For \(0\le a\le(1-\rho)^{1/d}\), let \(b=(a^d+\rho)^{1/d}\) and \(A_a=\{a<|x|<b\}\). Put
\[
 U_a(r)=2\int_r^1 s^{1-d}
            \big(\min((s^d-a^d)_+,\rho)-\rho s^d\big)\,ds
                  \quad(0\le r<1)
\]
and \(U_a(r)=0\) for \(r\ge1\). As in §1, the radial function \(x\mapsto U_a(|x|)\) is \(C^1\) and its image under \(L\) is \(\mathbf1_{A_a}-\rho\mathbf1_{B(0,1)}\). The integrand including the factor 2 has absolute value at most \(2s\). Thus \(U_a(0)\) is continuous in \(a\). At the left endpoint it is strictly positive. At the right endpoint the integrand is strictly negative on \(0<s<1\). Choose an interior \(a\) with \(U_a(0)=0\).

For this \(a\), the bracket in the integral changes sign once inside \((0,1)\), from negative to positive at \(s_0=a/(1-\rho)^{1/d}\in(a,b)\). Hence \(U_a\) strictly increases from zero on \([0,s_0]\) and strictly decreases to zero on \([s_0,1]\). It solves (1) with \(\Omega=B(0,1)\setminus\{0\}\), since the missing point changes no distributional density. The whole ball \(E=B(0,1)\) also satisfies (2). Indeed any integrable superharmonic test on \(E\) restricts to such a test on \(\Omega\), with unchanged integral. Both representatives give the same limiting measure. Membership of the origin in the larger representative alone gives no positivity of the obstacle solution there.
