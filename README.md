# EXOTICFOURSPHERE

**A 3D film, a companion paper and a Lean file that explain the preprint *Exotic four-spheres detected by Khovanov homology* (OpenAI, 4 December 2026).**

[![Ten scenes from the film, 40 seconds: a round wire sphere and a second sphere with a sheared grid; the torus knot T(2,5) drawn on a torus; six columns of Khovanov homology rising over a grid; a lasagna filling inside a ball; a body with four bars and four torus caps; a loop swept into a torus with a mirror copy; the camera inside the fraction tr(G)² / det G; a box spanned by three arrows that goes flat and opens again; a surface of matches with a gold arc; four beads that pass through two gates.](film/exotic-four-spheres.gif)](film/exotic-four-spheres-720p.mp4)

> **[Watch the film (720p, 7 min 24 s)](film/exotic-four-spheres-720p.mp4)** · **[1080p60 master](https://github.com/HarleyCoops/EXOTICFOURSPHERE/releases/download/film-2026-12-04/exotic-four-spheres-1080p60.mp4)** · **[Source paper (PDF, 177 pages)](paper.pdf)** · **[Companion paper (PDF, 9 pages)](companion/paper.pdf)** · **[Lean file](companion/Companion.lean)** · **[Manim source](production/mythos_scene.py)** · **[Run record](production/README.md)**

The smooth four-dimensional Poincaré conjecture says that a closed smooth 4-manifold with the homotopy type of $S^4$ is diffeomorphic to $S^4$.
On 4 December 2026 OpenAI released a preprint that says the conjecture is **false**. It builds homotopy 4-spheres from two knots. Inside each one, a single torus gives infinitely many independent classes in an invariant made from Khovanov homology. The standard $S^4$ has only one such class.
This film shows that argument in one continuous 3D world with nine stations. The run also wrote a 9-page paper and a Lean file that prove the elementary mathematics on screen.

**The result is a claim. It is not confirmed.** The preprint is not refereed, and it has no Lean proof. The section [Read this before you repeat the claim](#read-this-before-you-repeat-the-claim) gives the details. The film says the same in its first act and in its last act.

**Credit.** All of the mathematics is from the [OpenAI preprint](https://github.com/openai/math/tree/main/preprints/Exotic-four-spheres-detected-by-Khovanov-homology-December-4-2026) in [openai/math](https://github.com/openai/math) (Apache 2.0). The film, the companion paper and the Lean file only explain it. This repository is not affiliated with OpenAI.

![Contact sheet: twelve frames of the film. The two spheres; the knot T(2,5); the six columns of its Khovanov homology; the Euler characteristic with the cancelling pair in red; the lasagna filling; the construction with four caps; the torus pair; the zoom into tr(G)² / det G; the Vandermonde box; the four polygons with eleven slot tori; the surface of matches with a formal arc; the powers of t₀ after the two injections.](film/contact-sheet.jpg)

---

## The claim

The smooth four-dimensional Poincaré conjecture says:

> Every closed smooth 4-manifold that is homotopy equivalent to $S^4$ is diffeomorphic to $S^4$.

The question was open. In dimension seven the matching statement is false: Milnor found exotic 7-spheres in 1956. The paper says that the statement is **false in dimension four** too.

The paper builds a sequence of closed smooth 4-manifolds

```math
X_i = X\bigl(K(p_{i1}),\,K(p_{i2})\bigr), \qquad i \ge 1,
```

from two knots. Each $X_i$ is a homotopy 4-sphere, so Freedman's theorem makes it homeomorphic to $S^4$. The paper calls these manifolds *knot-bar spheres*. Its main theorem has three parts.

**Theorem 1.1 of the paper.** Let $X_i$ be any member of the sequence.

1. There is a normally framed oriented torus in $X_i$ with this property: take $j$ pairs of parallel copies of the torus, one copy of each orientation in every pair. For $j \ge 0$ these surfaces give **linearly independent classes** in the ordinary rational $\mathfrak{gl}_2$ skein lasagna module of $X_i$.
2. For every oriented smooth homotopy 4-sphere $S$, the manifold $`X_i \mathbin{\#} S`$ is homeomorphic to $S^4$ and **is not diffeomorphic to it**. Every handle decomposition of $`X_i \mathbin{\#} S`$ contains a 1-handle and a 3-handle. This includes $X_i$ itself.
3. Remove the interior of a coordinate ball from any sphere in part 2. The result is an exotic compact 4-ball that has **no smooth embedding in the standard $S^4$**.

On the standard $S^4$ the same module is as small as it can be: every surface misses a point, so it lies in a 4-ball, and its class is a multiple of the empty surface. On $X_i$ one torus already gives infinitely many independent classes. That difference is the proof that $X_i$ is not the standard sphere.

---

## The idea in six steps

These are the steps that the film shows. Each formula is from the paper.

**1. The detector.** Khovanov homology gives each link a bigraded group. Morrison, Walker and Wedrich used it to build the *skein lasagna module* of a smooth 4-manifold. A generator is a framed oriented surface in the manifold. Parts of the surface inside small 4-balls can be replaced by Khovanov homology classes on the boundaries of the balls. The module depends on the smooth structure.

**2. The sphere.** Start with a 4-manifold $O$ whose boundary is $Y$. Attach four *bars*. Two of the bars come from the exteriors of two parallel strands of the knots $K_0$ and $K_1$, crossed with a circle. Then close the four boundary components with caps $T_j^2 \times D^2$:

```math
X \;=\; W \cup_{\partial W} \coprod_{j=0}^{3} \bigl(T_j^2 \times D^2\bigr) \;=\; O \cup_Y Z .
```

The exterior $W$ has a free fundamental group of rank four. The four caps kill a free basis. With $\chi(X) = 2$ this makes $`X(K_0, K_1)`$ a homotopy 4-sphere for **every** pair of knots (Proposition 2.3).

**3. The torus and its squared trace.** Let a 3-dimensional cut contain $S^1 \times U$, where $U$ is a surface. A loop $\gamma$ in $U$ gives a torus $S^1 \times \gamma$. Two copies of this torus with opposite orientations give a function on the $\mathrm{PGL}_2$ characters of $\pi_1 U$:

```math
t(\gamma) \;=\; \operatorname{tr}(G)\,\operatorname{tr}(G^{-1}) \;=\; \frac{\operatorname{tr}(G)^2}{\det G}.
```

Here $G$ is a matrix for the projective holonomy around $\gamma$. A scalar multiple of $G$ gives the same number, so $t$ is well defined. Where $t$ varies, the powers $1, t, t^2, \dots$ are linearly independent. The power $t^j$ is the class of $j$ torus pairs.

**4. The puzzle.** Every local system on a closed homotopy sphere is trivial. So how can a trace that varies survive the gluing? The paper answers with two cuts of the same manifold. On one side the representations are matched around four circuits of strips, called *polygons*. The matching data do not vary along a rational curve through the chosen solution, but they do vary along a formal arc:

```math
t(u) \;=\; t_0 + t_1 u + \cdots, \qquad t_1 \text{ invertible}.
```

**5. The gluing.** The paper compares the closed evaluation with the cohomology of

```math
W^{\mathrm{fin}} \;=\; N_{\mathrm f} \otimes^{\mathbf L}_{R_{\mathrm f}} K_{\mathrm f},
```

and detects the tori through two injective maps

```math
\mathsf{A}_{\mathrm f} \;\hookrightarrow\; H^0_\delta N_{\mathrm f}^{+} \;\xrightarrow{\;-\otimes k_O\;}\; H^0_\delta W^{\mathrm{fin}} .
```

The powers of $t_0$ are independent in $\mathsf{A}_{\mathrm f}$, so the classes of the torus pairs are independent in $X_i$. A central tool is a theorem in annular Khovanov theory (Theorem 7.1): in the solid torus, the winding-zero heart is the tensor category of finite-dimensional graded representations of the arc group $\mathrm{PGL}_2[[u]]$.

**6. Handles and balls.** For a homotopy sphere $S$, let $P(S)$ be the complex that the theory gives to its puncture. Then

```math
P(X_i \mathbin{\#} S) \;\simeq\; P(X_i) \otimes_{\mathbb C} P(S),
```

and $`H^{*}P(X_i)`$ is infinite-dimensional. By the Künneth formula the cohomology of the left side is infinite-dimensional or zero. For $S^4$, and for every homotopy sphere that has a handle decomposition without 1-handles, the cohomology is one-dimensional. So $`X_i \mathbin{\#} S`$ is not standard and needs a 1-handle. The dual decomposition gives the 3-handle.

---

## Read this before you repeat the claim

- **The paper is a preprint. It is not refereed.** OpenAI released it on 4 December 2026 in [openai/math](https://github.com/openai/math), a collection of manuscripts that an unnamed internal OpenAI model produced. The README of that collection says that not every result is verified to the same degree, and that a result without a Lean formalization can have errors. It describes the manuscripts as "a form of raw research data".
- **There is no Lean formalization of this paper.** At commit [`231fff3`](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) the formalization catalogue of openai/math (`lean/formalization.yaml`) does not list it.
- **There is a Lean statement that the conjecture is false, but it uses a different proof.** The theorem `OAI.Geometry.SmoothPoincare.smooth_dimension_four_false` in [`lean/OAI/Geometry/SmoothPoincare.lean`](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Geometry/SmoothPoincare.lean) gets its exotic sphere from `Yamabe.exotic_four_sphere_exists`. That is the gauge-theoretic line of the companion papers [D] and [E]. The Khovanov paper says that the two proofs are independent. This repository has not built or checked that Lean library.
- **The proof uses a second unrefereed manuscript.** The integration theorem and the puncture obstruction are Theorems F:1.1 and F:6.9 of the companion [F], *Gluing, sweep operators and skein width in dimension four*.
- **Nobody independent has confirmed the result yet,** as far as this repository knows. A result this large needs months of expert reading. Treat the theorem as a claim until that reading is done.
- The film is **a map of the argument, not a proof**. It shows the objects and the order of the steps. It cannot show that each step is correct.
- The Lean file in this repository checks **elementary algebra only**. It does not formalize the theorem or any step of its proof.
- No independent reviewer has checked the film, the companion paper or the Lean file.

---

## The film

**443.7 s, rendered at 1920 × 1080, 60 fps** (327 animations, 1,188 s of render time). The file in this repository is a 720p, 30 fps copy (28 MB). The 1080p, 60 fps master (89 MB) is an asset of the GitHub release [`film-2026-12-04`](https://github.com/HarleyCoops/EXOTICFOURSPHERE/releases/tag/film-2026-12-04). The film has no narration: captions and the camera carry the explanation.

Each act opens with a headline. These are the nine headlines, in order.

| Act | Headline | What you see | Paper |
|---|---|---|---|
| 1 | Is every smooth 4-sphere the standard one? | A round sphere, and the same sphere with a different grid | §1, §1.1 |
| 2 | The detector: Khovanov homology | The knot $T(2,5)$; six columns over a grid of bidegrees; two of them cancel in the Jones polynomial | §1.1 |
| 3 | Now measure surfaces inside a 4-manifold. | A lasagna filling: input balls, links, a surface; on $S^4$ it shrinks into one ball | §1, §1.3 |
| 4 | Build a sphere from two knots. | The piece $O$, four bars, two knots, four loops, four caps | §2, Proposition 2.3 |
| 5 | One torus. Two orientations. One number. | A loop swept into a torus, its mirror copy, and the zoom into $\operatorname{tr}(G)^2/\det G$ | §1.2 |
| 6 | j pairs of tori give the power t to the j. | The parabola $(1, t, t^2)$ and a box of volume 3.75 that is flat only when two values agree | §1.2, Theorem 1.1(1) |
| 7 | A sphere has no room for a trace that varies. | A loop that shrinks; four polygons with $4+2+3+2 = 11$ slot tori; a surface of matches and a formal arc | §1.2, §2.2, §3.3 |
| 8 | Glue the pieces. The powers survive. | $`W^{\mathrm{fin}} = N_{\mathrm f} \otimes^{\mathbf L}_{R_{\mathrm f}} K_{\mathrm f}`$; a solid torus and the arc group; four beads through two gates | §1.5, Theorems 7.1, 10.6, 13.1 |
| 9 | So the sphere is exotic, if the proof holds. | A connected sum; the dimension count; a 1-handle; an exotic 4-ball; the status card | §1.4, Theorem 1.1(2), (3) |

The end card reads "A map of the argument, not the proof."

### What is computed and what is a schematic

The scene file computes these objects from formulas, and it asserts the mathematics when it is imported:

- the curve of the torus knot $T(2,5)$, and the six columns at the bidegrees $(0,3), (0,5), (2,7), (3,11), (4,11), (5,15)$ of its rational Khovanov homology;
- the polynomial $q^3 + q^5 + q^7 - q^{15}$, as the alternating sum of that table;
- the number $t = 9$ for the matrix $G$ with rows $(2, 1)$ and $(1, 1)$, and for $3G$;
- the Vandermonde box for $t = -1, \tfrac12, \tfrac32$ and its volume $3.75$;
- the slot counts $4, 2, 3, 2$ from table (2.3) of the paper;
- a real slice of the surface that equations (3.6) of the paper cut out, for the sample parameters $c = C = 1$, $h = H' = \tfrac12$. These are not the parameters of the paper.

These pictures are schematics, and the film says so: a 2-sphere stands for a 4-manifold; the lasagna filling; the body with four bars and four caps; the two sides $O$ and $Z$; the beads and gates.

### How it was made

- The input was one prompt and the paper. The prompt is in [`production/prompt.txt`](production/prompt.txt), without changes.
- The pipeline is [Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) at commit [`d0ab49f`](https://github.com/HarleyCoops/Math-To-Manim/commit/d0ab49fa73e887f51fd0568ba1667f109b9fde11), cloned and not changed.
- A Claude Fable 5.2 session answered the six Mythos stages and codegen through `scripts/operate_mythos_chain.py`. The harness validated each reply: the six JSON contracts, the Python syntax tree, each LaTeX fragment and the charter rules.
- Codegen wrote one Manim `ThreeDScene`, `ExoticFourSpheresJourney` (1,144 lines). The static check passed on the first attempt.
- A 480p test render on the production PC showed seven layout defects: a deck edge in the formula shots, two columns that overlapped, the knot partly outside the frame, a label column at the frame edge, a sheet seen edge-on, a formula too small to read, and a curve behind the formula card. The operator corrected the scene file and rebuilt the stage replies before the recorded run.
- The harness rendered 327 animations at 1920 × 1080, 60 fps, in 1,188 seconds, on a cloud Linux workspace set up with the pipeline's `scripts/bootstrap-render.sh`.
- The companion stages built the paper with pdflatex (9 pages) and checked the Lean file with Lean 4.33.1 and Mathlib `0df444a` (no `sorry`, 0 warnings).
- Known flaws: in a few shots the outgoing caption is still visible under the incoming one for half a second; the labels $(0,3)$ and $(0,5)$ in act 2 are close together; the knots on the two bars in act 4 are coils, not the satellite knots $K(p)$.

The full record is in [`production/`](production/README.md).

---

## The companion paper

![Three pages of the companion paper. Page 2: the Khovanov table of T(2,5) and the proposition that its alternating sum is q³ + q⁵ + q⁷ − q¹⁵. Page 3: the grid of bidegrees with the two cancelling entries ringed; the squared trace lemmas and the worked example t = 9. Page 6: the matching equations (3.6) and (3.7), the lemma on the sample conic, and its plot.](companion/paper-pages.png)

[`companion/paper.pdf`](companion/paper.pdf) ([LaTeX](companion/paper.tex)) is *One torus, infinitely many classes: a companion to the film Exotic Four-Spheres*. It has two kinds of statement.

**Proved in the companion** (elementary, complete proofs):

- $\operatorname{tr}(G)\operatorname{tr}(G^{-1}) = \operatorname{tr}(G)^2/\det G$ for $G \in \mathrm{GL}_2$, and invariance under $G \mapsto cG$;
- a linear relation among $1, t, \dots, t^{n-1}$ that holds at $n$ distinct values of $t$ is trivial (Vandermonde);
- if $`t(u) = t_0 + t_1 u + \cdots`$ with $t_1 \ne 0$, the powers of $t$ are linearly independent;
- the alternating sum over the Khovanov table of $T(2,5)$ is $q^3 + q^5 + q^7 - q^{15}$;
- a closed, simply connected 4-manifold with $\chi = 2$ is a homotopy 4-sphere;
- the monodromy identities $(T(2)T(1))^2 = (T(1)T(2))^2 = T(1)^3 = T(0)^2 = -I$ of §2.2 of the paper;
- the sample conic $x^2 - xy + y^2 - 2x + 1 = 0$ is equation (3.6) for $c = 1$, $h = \tfrac12$;
- independence passes back along a linear map, and $`\infty \cdot b \in \{0, \infty\}`$ for dimensions.

**Quoted from the preprint as claims** (not proved, not checked): Theorem 1.1, Theorem 2.2 and Proposition 2.3, Proposition 3.2, Theorem 7.1, Theorems 10.6 and 13.1, and the tensor formula of §1.4. Section 9 of the companion lists what is not proved.

---

## The Lean file

[`companion/Companion.lean`](companion/Companion.lean) imports only Mathlib. It has no `sorry`, no `admit`, no new axiom and no `native_decide`. Its theorems use the axioms `propext`, `Classical.choice` and `Quot.sound` only.

| Lean name | Statement |
|---|---|
| `squared_trace_formula` | $\operatorname{tr}(G)\operatorname{tr}(G^{-1}) = \operatorname{tr}(G)^2/\det G$ for an invertible $2 \times 2$ matrix over a field |
| `sqTrace_smul` | the squared trace of $cG$ equals the squared trace of $G$, for $c \ne 0$ |
| `sqTrace_example`, `sqTrace_example_scaled` | $t = 9$ for the matrix of the film and for 3 times that matrix |
| `powers_linearIndependent` | $1, X, X^2, \dots$ are linearly independent in $K[X]$ |
| `no_relation_at_distinct_values` | the Vandermonde argument |
| `vandermonde_film_values` | the determinant for $-1, \tfrac12, \tfrac32$ is $\tfrac{15}{4}$ |
| `jones_T25`, `euler_T25_11` | the Euler characteristic of the table of $T(2,5)$; the two entries at $j = 11$ cancel |
| `monodromy_products` | the four monodromy identities of §2.2 |
| `slot_count`, `slots_nodup` | 11 distinct slot tori on the four polygons |
| `betti_two_zero` | the arithmetic step $\chi = 2 \Rightarrow b_2 = 0$ |
| `conic_sample` | the plotted conic is equation (3.6) for the sample parameters |
| `top_mul_dichotomy`, `top_mul_ne_one` | $\infty \cdot b$ is $0$ or $\infty$, and is not $1$ |

The table of ranks of $\mathrm{Kh}(T(2,5))$ is an input of the file (a definition from the literature). The file does **not** contain Khovanov homology, skein lasagna modules or any topology.

To check the file again:

```bash
cd companion/lean
lake update && lake exe cache get
lake env lean ../Companion.lean
```

---

## Repository layout

| Path | Content |
|---|---|
| [`paper.pdf`](paper.pdf) | The source preprint, 177 pages, without changes |
| [`film/`](film/) | The film (720p), the preview GIF, the contact sheet, a poster frame |
| [`companion/`](companion/) | `paper.pdf`, `paper.tex`, `Companion.lean`, and the Lake project in `lean/` |
| [`production/`](production/) | The prompt, the six stage artifacts, the Manim scene, the manifest and the validation report |
| [`NOTICE.md`](NOTICE.md), [`LICENSE-APACHE-2.0.txt`](LICENSE-APACHE-2.0.txt) | Provenance and licence of `paper.pdf` |

The 1080p, 60 fps master (89 MB) is too large for the repository. It is an asset of the release [`film-2026-12-04`](https://github.com/HarleyCoops/EXOTICFOURSPHERE/releases/tag/film-2026-12-04).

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

This repository is not affiliated with OpenAI. The film, the companion paper and the Lean file only explain the paper.
