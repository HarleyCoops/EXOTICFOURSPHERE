# EXOTICFOURSPHERE

**A 3D film that explains the preprint *Exotic four-spheres detected by Khovanov homology* (OpenAI, 4 December 2026). The film is in production. This page tells you what the paper says and what will land here.**

> **Status, 4 December 2026.** The paper is in this repository now: **[paper.pdf](paper.pdf)** (177 pages).
> The film, a companion paper and a Lean file are not here yet. The section [What is coming](#what-is-coming) lists them.
> The section [Read this before you repeat the claim](#read-this-before-you-repeat-the-claim) says how far the result is checked.

---

## The claim

The smooth four-dimensional Poincaré conjecture says:

> Every closed smooth 4-manifold that is homotopy equivalent to $S^4$ is diffeomorphic to $S^4$.

The question was open. In dimension seven the matching statement is false: Milnor found exotic 7-spheres in 1956. The paper says that the statement is **false in dimension four** too.

The paper builds a sequence of closed smooth 4-manifolds

$$X_i = X\bigl(K(p_{i1}),\,K(p_{i2})\bigr), \qquad i \ge 1,$$

from two knots. Each $X_i$ is a homotopy 4-sphere, so Freedman's theorem makes it homeomorphic to $S^4$. The paper calls these manifolds *knot-bar spheres*. Its main theorem has three parts.

**Theorem 1.1 of the paper.** Let $X_i$ be any member of the sequence.

1. There is a normally framed oriented torus in $X_i$ with this property: take $j$ pairs of parallel copies of the torus, one copy of each orientation in every pair. For $j \ge 0$ these surfaces give **linearly independent classes** in the ordinary rational $\mathfrak{gl}_2$ skein lasagna module of $X_i$.
2. For every oriented smooth homotopy 4-sphere $S$, the manifold $X_i \mathbin{\#} S$ is homeomorphic to $S^4$ and **is not diffeomorphic to it**. Every handle decomposition of $X_i \mathbin{\#} S$ contains a 1-handle and a 3-handle. This includes $X_i$ itself.
3. Remove the interior of a coordinate ball from any sphere in part 2. The result is an exotic compact 4-ball that has **no smooth embedding in the standard $S^4$**.

On the standard $S^4$ the same module is as small as it can be: every surface misses a point, so it lies in a 4-ball, and its class is a multiple of the empty surface. On $X_i$ one torus already gives infinitely many independent classes. That difference is the proof that $X_i$ is not the standard sphere.

---

## The idea in six steps

These are the steps that the film will show. Each formula is from the paper.

**1. The detector.** Khovanov homology gives each link a bigraded group. Morrison, Walker and Wedrich used it to build the *skein lasagna module* of a smooth 4-manifold. A generator is a framed oriented surface in the manifold. Parts of the surface inside small 4-balls can be replaced by Khovanov homology classes on the boundaries of the balls. The module depends on the smooth structure.

**2. The sphere.** Start with a 4-manifold $O$ whose boundary is $Y$. Attach four *bars*. Two of the bars come from the exteriors of two parallel strands of the knots $K_0$ and $K_1$, crossed with a circle. Then close the four boundary components with caps $T_j^2 \times D^2$:

$$X \;=\; W \cup_{\partial W} \coprod_{j=0}^{3} \bigl(T_j^2 \times D^2\bigr) \;=\; O \cup_Y Z .$$

The exterior $W$ has a free fundamental group of rank four. The four caps kill a free basis. With $\chi(X) = 2$ this makes $X(K_0, K_1)$ a homotopy 4-sphere for **every** pair of knots (Proposition 2.3).

**3. The torus and its squared trace.** Let a 3-dimensional cut contain $S^1 \times U$, where $U$ is a surface. A loop $\gamma$ in $U$ gives a torus $S^1 \times \gamma$. Two copies of this torus with opposite orientations give a function on the $\mathrm{PGL}_2$ characters of $\pi_1 U$:

$$t(\gamma) \;=\; \operatorname{tr}(G)\,\operatorname{tr}(G^{-1}) \;=\; \frac{\operatorname{tr}(G)^2}{\det G}.$$

Here $G$ is a matrix for the projective holonomy around $\gamma$. A scalar multiple of $G$ gives the same number, so $t$ is well defined. Where $t$ varies, the powers $1, t, t^2, \dots$ are linearly independent. The power $t^j$ is the class of $j$ torus pairs.

**4. The puzzle.** Every local system on a closed homotopy sphere is trivial. So how can a trace that varies survive the gluing? The paper answers with two cuts of the same manifold. On one side the representations are matched around four circuits of strips, called *polygons*. The matching data do not vary along a rational curve through the chosen solution, but they do vary along a formal arc:

$$t(u) \;=\; t_0 + t_1 u + \cdots, \qquad t_1 \text{ invertible}.$$

**5. The gluing.** The paper compares the closed evaluation with the cohomology of

$$W^{\mathrm{fin}} \;=\; N_{\mathrm f} \otimes^{\mathbf L}_{R_{\mathrm f}} K_{\mathrm f},$$

and detects the tori through two injective maps

$$\mathsf{A}_{\mathrm f} \;\hookrightarrow\; H^0_\delta N_{\mathrm f}^{+} \;\xrightarrow{\;-\otimes k_O\;}\; H^0_\delta W^{\mathrm{fin}} .$$

The powers of $t_0$ are independent in $\mathsf{A}_{\mathrm f}$, so the classes of the torus pairs are independent in $X_i$. A central tool is a theorem in annular Khovanov theory (Theorem 7.1): in the solid torus, the winding-zero heart is the tensor category of finite-dimensional graded representations of the arc group $\mathrm{PGL}_2[[u]]$.

**6. Handles and balls.** For a homotopy sphere $S$, let $P(S)$ be the complex that the theory gives to its puncture. Then

$$P(X_i \mathbin{\#} S) \;\simeq\; P(X_i) \otimes_{\mathbb C} P(S),$$

and $H^{*}P(X_i)$ is infinite-dimensional. By the Künneth formula the cohomology of the left side is infinite-dimensional or zero. For $S^4$, and for every homotopy sphere that has a handle decomposition without 1-handles, the cohomology is one-dimensional. So $X_i \mathbin{\#} S$ is not standard and needs a 1-handle. The dual decomposition gives the 3-handle.

---

## Read this before you repeat the claim

- **The paper is a preprint. It is not refereed.** OpenAI released it on 4 December 2026 in [openai/math](https://github.com/openai/math), a collection of manuscripts that an unnamed internal OpenAI model produced. The README of that collection says that not every result is verified to the same degree, and that a result without a Lean formalization can have errors. It describes the manuscripts as "a form of raw research data".
- **There is no Lean formalization of this paper.** At commit [`231fff3`](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) the formalization catalogue of openai/math (`lean/formalization.yaml`) does not list it.
- **There is a Lean statement that the conjecture is false, but it uses a different proof.** The theorem `OAI.Geometry.SmoothPoincare.smooth_dimension_four_false` in [`lean/OAI/Geometry/SmoothPoincare.lean`](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Geometry/SmoothPoincare.lean) gets its exotic sphere from `Yamabe.exotic_four_sphere_exists`. That is the gauge-theoretic line of the companion papers [D] and [E]. The Khovanov paper says that the two proofs are independent. This repository has not built or checked that Lean library.
- **The proof uses a second unrefereed manuscript.** The integration theorem and the puncture obstruction are Theorems F:1.1 and F:6.9 of the companion [F], *Gluing, sweep operators and skein width in dimension four*.
- **Nobody independent has confirmed the result yet,** as far as this repository knows. A result this large needs months of expert reading. Treat the theorem as a claim until that reading is done.
- The film will be **a map of the argument, not a proof**. It will show the objects and the order of the steps. It cannot show that each step is correct.

---

## What is coming

| Item | Where it will be | State |
|---|---|---|
| Source paper, 177 pages | [`paper.pdf`](paper.pdf) | **Here now** |
| The film: one continuous 3D world, every formula typeset in LaTeX | this README, `film/` and a GitHub release | In production |
| Preview GIF and contact sheet | this README, `film/` | After the render |
| Companion paper: the steps of the film, written out with the paper's formulas | `companion/paper.pdf`, `companion/paper.tex` | After the film |
| Lean file: the elementary algebra that the film shows, checked with Lean 4 and Mathlib | `companion/Companion.lean` | After the film |
| Run record: the prompt, the six stage artifacts, the Manim source, the manifest | `run/` | With the film |

The Lean file will **not** formalize the theorem. Mathlib has no skein lasagna modules. The file will check small facts that the film puts on screen, for example that $\operatorname{tr}(G)\operatorname{tr}(G^{-1}) = \operatorname{tr}(G)^2/\det G$ for an invertible $2 \times 2$ matrix, that this number does not change when $G$ is multiplied by a scalar, and that the powers $1, t, t^2, \dots$ are linearly independent.

### The planned acts

The plan can change during production. The film that lands here is the reference.

| Act | What you will see | Paper |
|---|---|---|
| 1 | The question: is every smooth homotopy 4-sphere the standard one? | §1 |
| 2 | Two kinds of "the same": homeomorphic and diffeomorphic | §1.1 |
| 3 | A knot in space and its Khovanov homology, the detector | §1.1 |
| 4 | Surfaces in a 4-manifold: the skein lasagna module, and why $S^4$ gives the smallest one | §1, §1.3 |
| 5 | The construction: $O$, four bars, four caps, two knots | §2 |
| 6 | Why it is a homotopy sphere: four loops, four caps, $\chi = 2$ | Theorem 2.2, Proposition 2.3 |
| 7 | One torus, two orientations, and the squared trace $t(\gamma)$ | §1.2 |
| 8 | The powers $1, t, t^2, \dots$ leave every finite-dimensional space | §1.2 |
| 9 | The puzzle: how can a trace that varies survive the gluing? Two cuts, four polygons, a formal arc | §1.2, §3 |
| 10 | The gluing: $W^{\mathrm{fin}}$, the arc group $\mathrm{PGL}_2[[u]]$ and two injections | §1.5, Theorems 7.1, 10.6, 13.1 |
| 11 | Connected sums, handles and an exotic 4-ball | §1.4 |
| 12 | What is checked and what is not | this README |

---

## How the film is made

The film comes from [Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim), which turns a question about a mathematical idea into a film.

- The input is one prompt and the paper. Nobody writes a film brief by hand.
- Six agents work in a chain: intent, knowledge map, curriculum, mathematics dossier, shot list, scene specification. A seventh step writes one Manim `ThreeDScene`.
- A harness checks each reply: the JSON contracts, the Python syntax tree, each LaTeX fragment, and the rules of the pipeline's Cinematic Charter (one continuous 3D world, a zoom into every formula, computed geometry, honest pictures).
- Manim renders the scene at 1920 × 1080.
- Two more steps write the companion paper and the Lean file. `pdflatex` builds the paper. Lean and Mathlib check the Lean file.

Claude Fable 5.2 operates the chain for this film. The pipeline is used as it is in the Math-To-Manim repository at commit [`d0ab49f`](https://github.com/HarleyCoops/Math-To-Manim/commit/d0ab49fa73e887f51fd0568ba1667f109b9fde11). This repository does not change it.

The film will have no narration. No independent reviewer will have checked the film or the companions when they land. This page will say so.

---

## Credit and licence

**All of the mathematics is OpenAI's.** The theorem, the construction and the proof are from:

> OpenAI, *Exotic four-spheres detected by Khovanov homology*, OpenAI Math Release preprint, 4 December 2026.
> [openai/math/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026](https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026)

`paper.pdf` in this repository is a copy of that manuscript without changes (git blob `a034a58af9c6fb7cf5ef050df60a3037b49ac85c`, the same blob as `paper.pdf` in openai/math at commit `231fff3`). openai/math is under the Apache License 2.0. The licence text is in [`LICENSE-APACHE-2.0.txt`](LICENSE-APACHE-2.0.txt), and [`NOTICE.md`](NOTICE.md) says which files it covers. OpenAI writes that it leaves questions of credit, precedence and concurrent work to the mathematical community.

The paper builds on the skein lasagna modules of Morrison, Walker and Wedrich, on Khovanov homology, on Freedman's classification, and on the other works in its list of 58 references and 5 companion manuscripts.

To cite the paper, use the entry from its directory in openai/math:

```bibtex
@misc{OAI:Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026,
  author = {{OpenAI}},
  title = {{Exotic four-spheres detected by Khovanov homology}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026/paper.pdf}{OAI:Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026}},
  year = {2026}
}
```

This repository is not affiliated with OpenAI. The film and the companions will only explain the paper.
