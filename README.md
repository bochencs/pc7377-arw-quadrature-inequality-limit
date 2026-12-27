# PC-7377: Interior Local Equilibrium and Quadrature-Inequality Limit for Activated Random Walk from a Filled Region

Complete solution to OpenPhysics Commons problem **PC-7377** (*Quadrature-inequality limit for activated random walk from a filled region*) in every dimension $d \ge 1$ and for every finite sleep rate $\lambda > 0$.

## Main Results

1. **Macroscopic weak and $L^2$ convergence (`PROOF.md`, §1 & §§5–6; Part I of `paper.pdf`)**:
   - For any bounded open set $A \subset \mathbb{R}^d$ with $|\partial A| = 0$, the terminal sleeper field $S_L$ from one active particle per mesh site in $A \cap L^{-1}\mathbb{Z}^d$ converges weakly in probability (and in $L^2$ against every bounded continuous test function, including cell-extended fields) to $\rho \mathbf{1}_{\Omega}\,dx$, where $\rho = \zeta_c(d,\lambda) = \zeta_a(d,\lambda)$ equals the point-source density and $\Omega = \{u > 0\}$ is the unique finite-volume quadrature domain up to null sets.
   - More generally, proves weak and $L^2$ convergence for any sequence of deterministic finite active inputs $\sigma_L \Rightarrow \sigma$ whenever $|D \setminus \mathcal{O}| = 0$ and $\rho |D| = \sigma(\mathbb{R}^d) < \infty$, including critical plateaus satisfying the quadrature inequality (§6).
2. **Uniform local equilibrium and empirical pattern $L^2$ limit (`PROOF.md`, §§1–4)**:
   - On every compact subset $K$ of the strictly active Green-excess region $\mathcal{O}$ and every fixed finite window $B \subset \mathbb{Z}^d$, proves uniform total-variation convergence $\sup_{w/L \in K} \|\mathcal{L}((S_L(w+z))_{z \in B}) - \nu_B\|_{\mathrm{TV}} \to 0$ and $L^2$ convergence of empirical pattern frequencies along arbitrary growing deterministic site sets $I_L/L \subset K$.
3. **Self-contained supporting proofs (`SUPPORTING_LOCAL.md`, `SUPPORTING_OBSTACLE.md`; Parts II–III of `paper.pdf`)**:
   - Provides complete self-contained proofs of the killing-and-Poisson restoration comparison and the obstacle characterization of $\Omega$, building on the accepted finite-graph monotonicity theorems of Issue #9698 (PC-13977).

## Repository Contents

- `paper.pdf` / `paper/main.tex` — Complete compiled manuscript (Parts I–III).
- `PROOF.md` — Main proof of local equilibrium and the quadrature-inequality limit (§§1–7).
- `SUPPORTING_LOCAL.md` — Killing-and-Poisson restoration comparison and point-drive density identification.
- `SUPPORTING_OBSTACLE.md` — Obstacle solution $u$ and quadrature domain characterization $\Omega = \{u > 0\}$.
- `AI_TRAJECTORY.md` & `trace/session_trace.jsonl` — Sanitized AI derivation and verification trace.
- `CITATION.cff`, `SHA256SUMS` — Citation metadata and SHA-256 manifest.
