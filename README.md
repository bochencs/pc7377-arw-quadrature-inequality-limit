# PC-7377: Interior Local Equilibrium and Quadrature-Inequality Limit for Activated Random Walk from a Filled Region

Complete self-contained solution to OpenPhysics Commons problem **PC-7377** (*Quadrature-inequality limit for activated random walk from a filled region*) in every dimension $d \ge 1$ and for every finite sleep rate $\lambda > 0$.

## Main Results

1. **Macroscopic weak and $L^2$ convergence (`PROOF.md`, §1 & §§5–6; Part I of `paper.pdf`)**:
   - For any bounded open set $A \subset \mathbb{R}^d$ with $|\partial A| = 0$, the terminal sleeper field $S_L$ from one active particle per mesh site in $A \cap L^{-1}\mathbb{Z}^d$ converges weakly in probability (and in $L^2$ against every bounded continuous test function, including cell-extended fields) to $\rho \mathbf{1}_{\Omega}\,dx$, where $\rho = \zeta_c(d,\lambda) = \zeta_a(d,\lambda)$ is identified self-containedly with the point-source density and $\Omega = \{u > 0\}$ is the unique finite-volume quadrature domain up to null sets.
   - More generally, proves weak and $L^2$ convergence for any sequence of deterministic finite active inputs $\sigma_L \Rightarrow \sigma$ whenever $|D \setminus \mathcal{O}| = 0$ and $\rho |D| = \sigma(\mathbb{R}^d) < \infty$, including critical plateaus satisfying the quadrature inequality (§6), and extends to arbitrary deterministic finite-measure inputs (`SUPPORTING_RESTORE.md`, §7, (R14)–(R17)).
2. **Uniform local equilibrium and empirical pattern $L^2$ limit (`PROOF.md`, §§1–4)**:
   - On every compact subset $K$ of the strictly active Green-excess region $\mathcal{O}$ and every fixed finite window $B \subset \mathbb{Z}^d$, proves uniform total-variation convergence $\sup_{w/L \in K} \|\mathcal{L}((S_L(w+z))_{z \in B}) - \nu_B\|_{\mathrm{TV}} \to 0$ and $L^2$ convergence of empirical pattern frequencies along arbitrary growing deterministic site sets $I_L/L \subset K$.
3. **Self-contained restoration, density-identification, and obstacle proofs (Parts II–IV of `paper.pdf`)**:
   - `SUPPORTING_RESTORE.md` (Part II): Completely self-contained proofs of the finite-graph algebra `(R1)–(R6)` (restating Issue #9698), the killing-and-Poisson restoration comparison `(R7)–(R10)` supplying `PROOF.md` (7), wired limits, stationarity, and mixing `(R11)–(R13)`, and the general finite-measure extension `(R14)–(R17)`. Includes a cross-reference table mapping all notation from the initial revision.
   - `SUPPORTING_DENSITY.md` (Part III): Completely self-contained proof in every dimension $d \ge 1$ of the source-free local sleeper estimate `(D2)`, the outer-boundary estimate `(D3)`, the inner-radius visit bound `(D4)`, full shape containment $B(0,(1-\epsilon)R) \subset \mathcal{V} \subset B(0,(1+\epsilon)R)$, and $n/|\mathcal{V}| \to \rho$ in probability and in every finite $L^p$ `(D5)`, identifying $\zeta_a = \rho = \zeta_c$ (including both endpoints in $d = 1$) without relying on external shape theorems.
   - `SUPPORTING_OBSTACLE.md` (Part IV): Obstacle solution $u$ and quadrature domain characterization $\Omega = \{u > 0\}$.

## Verification

An exact rational symbolic check (`scripts/check_restore.py`) independently verifies the finite-chain derivative identity and increasing-test restoration comparisons on a 24-state two-site chain with loops, ordinary exits, and marked restoration targets (requires `sympy`):

```bash
uv run --with sympy python3 scripts/check_restore.py
```

Observed output:

```text
24 states, 6 upsets
105 derivatives, 3150 weighted comparisons
```

## Repository Contents

- `paper.pdf` / `paper/main.tex` — Complete compiled self-contained manuscript (Parts I–IV).
- `PROOF.md` — Main proof of local equilibrium and the quadrature-inequality limit (§§1–7).
- `SUPPORTING_RESTORE.md` — Self-contained finite algebra, killing-and-Poisson restoration comparison `(R1)–(R10)`, wired limits/mixing `(R11)–(R13)`, and general finite-measure limit `(R14)–(R17)`.
- `SUPPORTING_DENSITY.md` — Self-contained point-source density identification `(D1)–(D5)` in all dimensions $d \ge 1$.
- `SUPPORTING_OBSTACLE.md` — Obstacle solution $u$ and quadrature domain characterization $\Omega = \{u > 0\}$.
- `scripts/check_restore.py` — Exact rational verification of the two-site restoration derivative identities and weighted comparisons.
- `audit/RESTORE_REVIEW.md` — Independent step-by-step audit of `SUPPORTING_RESTORE.md` and `scripts/check_restore.py`.
- `AI_TRAJECTORY.md` & `trace/session_trace.jsonl` — Sanitized AI derivation and verification trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 manifest.
