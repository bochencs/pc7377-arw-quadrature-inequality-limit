# Independent check of the restoration and general input arguments

Independent audit of `SUPPORTING_`SUPPORTING_RESTORE.md`` (§§1–7) and `scripts/`scripts/check_restore.py`` for PC-7377, checking the finite algebra (R1)–(R6), the killing-and-Poisson restoration comparison (R7)–(R10) supplying inequality (7), wired stationarity/mixing (R11)–(R13), the general finite-measure extension (R14)–(R17), and the threshold convention in arXiv:2210.04779v2. No blocking gap was found.

## 1. Formulae (R1)–(R7)

A jump from a multiply occupied site can immediately wake a sleeper at its destination. Moving an arrival forward across such a jump preserves the local count and the legality of that jump. The two histories for one active particle are sleep then arrival, or arrival then ineffective sleep. Each ends with two active particles. The same local argument treats a loop as a departure followed by an arrival. Thus replay and the first excess argument both apply.

For two added particles at a site carrying a sleeper, the first jump leaves two active particles there before the destination arrival. This is precisely one addition to the original sleeper. Hence (R1) includes that case. For repeated powers of a square-free monomial, the coefficient system has matrix \(I-P_{BB}\). A uniform chance to exit \(B\) within finitely many jumps ensures invertibility, including for loops. The products of distinct stable variables span all the sleeper states, so the algebra has exactly the dimension used in §1.

Substitution \(x_i=0\) retains no-visit histories for active monomials. For occupied basis vectors its sign is negative. I recover the correction to commuting deletion past vacancy extension as
\[
 D_i E_j-E_j^{-i}D_i^{-j}
 =-t_i(M_i E_j^{-i}-E_j^{-i}M_i^{-j})\Pi_{i1}^{-j}.
\]
The difference in parentheses counts trajectories reaching the vacant \(j\) while avoiding \(i\). Both summands in (R5) are therefore positive on the cone. Equation (R6) uses annihilation of the ideal \((x_i)\) by \(x_i-m_i\). Repeated factors \(q_i I+s_i A_i\) leave the cone invariant and decrease each coordinate on it. Thus the discarded tail is bounded by twice the initial mass times the survival probability of a killed walk.

For (R7), the convolution weights before and after applying \(D_j(1)\) differ by \(b(m+l)-b(m)\). This is nonnegative for every increasing weight. Initial rejections translate the weight by a fixed nonnegative integer conditional on the initial decisions. A Poisson mixture preserves the cone by integrability. These arguments require active inputs as specified.

## 2. Derivatives and Q (7)

At any chosen decision the failed continuation uses fresh instructions beyond the revealed history. Its law followed by a fresh addition at \(w\) equals the successful continuation by abelianness. This also covers a designated jump back to its origin. Summing the differences over the decision tree marks each failure once after multiplication by \(1-\theta\). No independence of the terminal set from the number of failures is used. For \(q+k\) particles the derivative norm bound \(2(q+k)/(1-\theta)\) justifies the Poisson mixture. Differentiating Poisson weights independently gives the second identity in (R8).

Along the segment in §4, the positive part of \(N/(1-\theta)-a\) is an allowed increasing weight. Its negative part has magnitude at most \(a\mathbf1_{\{N<a\}}\). The oscillation bound for the test is one, so integration costs exactly \(a(\theta_1-\theta_0)=T\). In the stopped experiment all choices to enter \(w\) can be generated before their admission marks. An admitted particle at \(w\) takes no action during the replay. Thus the guaranteed failures have the stated conditional binomial law given the number of arrivals. Including the original admission decisions gives the version with \(K\). This verifies (R10) with either convention and supplies Q (7) directly.

I checked the argument independently on the two-site chain in `scripts/check_restore.py`. Both sites have loops, ordinary exits, and options to the same marked target. For each of three rational restoration probabilities I inverted the full physical transition matrix on 24 states. I separately resolved the polynomial coefficients in the failure count by excluding failed transitions from the matrix inverse and reinserting them successively. The bound of four particles limits failures and allows arbitrarily many repeated visits. All 105 exact derivative identities with varying initial admissions and all 3,150 weighted increasing-test comparisons passed. The tests cover every upper set and every indicator of a kill-count upper tail through four. This checks the finite model only.

## 3. Stationarity, collection and threshold

In (R11) both comparisons start from the same disjoint product law. Summing their one-site discrepancy bounds accounts for the factor two. In a finite connected cube the auxiliary walk has a positive probability of adding a new site at each proper subset. This proves convergence of the point drive without assuming its transition chain irreducible for a single driving site. Full-space termination follows by pushing particles along \(e_1\) until each occupied site carries one, then sleeping all actives. A finite successful history fits in every sufficiently large box.

For collection, first keep the cube, \(T,\theta_0,\theta_1\) fixed and send the input scale to infinity. Then restore the fixed cube completely before sending \(T\) and finally its radius to infinity. The binomial bound needs no uniformity as \(\theta_1\uparrow1\). The domination of the stopped sleepers in Q (6) uses only finite-domain comparison and stationarity. Thus local convergence is not used to prove collection.

At a common rank-clock ring, equal local counts and more arrivals preserve acceptance. Independent particle jump clocks give the finite bound on the expected population maximum, and the locally finite rank bound gives eventual agreement on bounded time intervals. Synchronous rounds have the same total counts by least action in both directions. For the infinite-jump test the rank-specific independent walk count has mean one and second moment at most two. This prevents positive probability of an escaping label in the finite-count case.

In (R12) the no-visit mass tends to zero for each fixed added list. The half-lazy adjacent coupling uses total probability \(1/d\) for unmatched moves in the differing coordinate. Common moves in the other coordinates have total probability \((d-1)/(2d)\), leaving a nonnegative joint hold probability. Recurrence gives constancy in each added position. The sum of marginal increments is bounded by the added count because exit counts increase on common stacks. Translation invariance forces every increment to vanish. I checked the strict upper bound on the threshold in Asselah, Forien and Gaudillière, §1.1 and Theorem 1.1, for the same Poisson input, unit jump rate and dimensions \(d\ge1\).

## 4. General finite input

In (R15) the ordered coupling is on the entire field. Conservation makes the discrepancy in any box bounded by the deterministic total added mass. For the compact source construction I checked the radial derivative \(F'(r)=-2r^{1-d}/\omega_d\) including the jump for \(d=1\). The comparison function \(W\) has zero derivative at the outer radius, so zero extension introduces no surface term. The sign of the absorption comparison gives \(v_{\epsilon'}\le v_\epsilon\) for \(\epsilon'<\epsilon\). In the region of positivity away from the source the function \(u_j-\rho|\,\cdot-x|^2\) is harmonic. The resulting quadratic growth at the sphere contradicts the uniform exterior gradient bound for large \(|x|\). This bounds all supports before passing to the limit.

At a zero \(z\), superharmonic averaging gives (R16) since \({\cal L}(u_j-\rho|\,\cdot-z|^2)=f_j-m_j+\rho\ge0\). Recentring covers yields absolute continuity on the contact set. For a density point of that set the scaled functions converge to zero in measure. Uniform integrability follows from the translated locally integrable potential and the interior bound for the harmonic remainder. The rescaled distributional Laplacian therefore has zero limiting density there. This proves equality of the measures on the contact set even when the original source has atoms elsewhere.

For the reverse strict witness implication, the boundary expectation is evaluated at contact points. Both potential integrals there agree and are bounded by the potential of the bounded final density. Thus the cancellation remains valid for an infinite potential at the starting pole. Exhaustion, the dyadic box lower bounds, mass conservation and the common-part argument then give (R14)–(R17). Truncation at continuity radii handles unbounded support. No sitewise conclusion on a critical plateau follows from this part.

This review concerns the replacement in RESTORE and its links to Q. The separate shape estimates and the radial interpolation in `SUPPORTING_DENSITY.md` have distinct proofs. I did not verify the proof of the external threshold theorem or any public submission status.
