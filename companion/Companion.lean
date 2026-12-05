/-
Companion.lean — the elementary algebra shown in the film "Exotic Four-Spheres".

WHAT THIS FILE PROVES
  * `squared_trace_formula`  : for an invertible 2 × 2 matrix G over a field,
                               tr(G) · tr(G⁻¹) = tr(G)² / det(G).
  * `sqTrace_smul`           : the squared trace tr(G)² / det(G) does not change when G is
                               multiplied by a nonzero scalar, so it is a function on PGL₂.
  * `sqTrace_example`, `sqTrace_example_scaled` : the worked example of the film, t = 9.
  * `powers_linearIndependent` : the powers 1, X, X², … are linearly independent in K[X].
  * `no_relation_at_distinct_values` : a linear relation c₀ + c₁ t + … = 0 that holds at
                               n distinct values of t (n = number of coefficients) is trivial.
  * `vandermonde_film_values` : the determinant for t = −1, 1/2, 3/2 is 15/4 = 3.75.
  * `jones_T25`, `euler_T25_*` : the graded Euler characteristic of the table of ranks of the
                               rational Khovanov homology of T(2,5) is q³ + q⁵ + q⁷ − q¹⁵,
                               and the two entries in quantum degree 11 cancel.
  * `slot_count`, `slots_nodup` : the four polygons of table (2.3) carry 4 + 2 + 3 + 2 = 11
                               distinct slot tori.
  * `monodromy_products`     : the matrix identities (T(2)T(1))² = (T(1)T(2))² = T(1)³ = T(0)² = −I
                               of Section 2.2 of the paper, for T(k) = [[k, 1], [−1, 0]].
  * `betti_two_zero`         : the arithmetic step χ = 2 ⇒ b₂ = 0 of Proposition 2.3.
  * `conic_sample`           : the curve plotted in the film solves equation (3.6) of the paper
                               for the sample parameters c = 1, h = 1/2.
  * `top_mul_dichotomy`, `top_mul_ne_one` : ∞ · b is 0 or ∞, never 1 (the dimension count
                               behind the connected-sum step).

WHAT THIS FILE DOES NOT PROVE
  It does not formalise the theorem of the paper, or any step of its proof. Mathlib has no
  Khovanov homology and no skein lasagna modules. The table of ranks of Kh(T(2,5)) is an
  input here (a definition), not a result. Nothing here shows that an exotic 4-sphere exists.

SOURCE
  OpenAI, "Exotic four-spheres detected by Khovanov homology", OpenAI Math Release preprint,
  4 December 2026, github.com/openai/math (Apache-2.0). The formulas `t = tr(G) tr(G⁻¹) =
  tr(G)²/det(G)` (Section 1.2), table (2.3) and equation (3.6) are quoted from it. No proof
  is adapted from it.

TOOLCHAIN
  Lean 4 (leanprover/lean4:v4.33.1), Mathlib revision 0df444a360eaa60ab8c11dca51a86af692955474.
-/
import Mathlib

open Matrix Polynomial

namespace ExoticFourSpheres

/-! ## The squared trace -/

/-- The squared trace of a 2 × 2 matrix: `tr(G)² / det(G)`. -/
noncomputable def sqTrace {K : Type*} [Field K] (G : Matrix (Fin 2) (Fin 2) K) : K :=
  G.trace ^ 2 / G.det

/-- For a 2 × 2 matrix the adjugate has the same trace. -/
theorem trace_adjugate_two {R : Type*} [CommRing R] (G : Matrix (Fin 2) (Fin 2) R) :
    G.adjugate.trace = G.trace := by
  rw [Matrix.adjugate_fin_two, Matrix.trace_fin_two, Matrix.trace_fin_two]
  simp [add_comm]

/-- `tr(G) · tr(G⁻¹) = tr(G)² / det(G)` for an invertible 2 × 2 matrix over a field. -/
theorem squared_trace_formula {K : Type*} [Field K] (G : Matrix (Fin 2) (Fin 2) K)
    (h : G.det ≠ 0) : G.trace * G⁻¹.trace = G.trace ^ 2 / G.det := by
  rw [Matrix.inv_def, Matrix.trace_smul, trace_adjugate_two, Ring.inverse_eq_inv', smul_eq_mul]
  field_simp

/-- The squared trace does not change when the matrix is multiplied by a nonzero scalar. -/
theorem sqTrace_smul {K : Type*} [Field K] (c : K) (hc : c ≠ 0) (G : Matrix (Fin 2) (Fin 2) K)
    (h : G.det ≠ 0) : sqTrace (c • G) = sqTrace G := by
  unfold sqTrace
  rw [Matrix.trace_smul, Matrix.det_smul, smul_eq_mul]
  simp only [Fintype.card_fin]
  field_simp

/-- The matrix of the worked example of the film. -/
def exampleG : Matrix (Fin 2) (Fin 2) ℚ := !![2, 1; 1, 1]

/-- The worked example: trace 3, determinant 1, squared trace 9. -/
theorem sqTrace_example : sqTrace exampleG = 9 := by
  unfold sqTrace exampleG
  rw [Matrix.trace_fin_two, Matrix.det_fin_two]
  norm_num

/-- Three times the matrix gives the same squared trace. -/
theorem sqTrace_example_scaled : sqTrace ((3 : ℚ) • exampleG) = 9 := by
  rw [sqTrace_smul 3 (by norm_num) exampleG, sqTrace_example]
  unfold exampleG
  rw [Matrix.det_fin_two]
  norm_num

/-! ## Powers never become dependent -/

/-- The powers `1, X, X², …` are linearly independent in `K[X]`. -/
theorem powers_linearIndependent (K : Type*) [Field K] :
    LinearIndependent K (fun j : ℕ => (X : K[X]) ^ j) := by
  have h := (Polynomial.basisMonomials K).linearIndependent
  have e : (fun j : ℕ => (X : K[X]) ^ j) = ⇑(Polynomial.basisMonomials K) := by
    funext j
    simp [Polynomial.coe_basisMonomials, Polynomial.X_pow_eq_monomial]
  rw [e]
  exact h

/-- If `c₀ + c₁ t + … + c_{n-1} t^{n-1} = 0` at `n` distinct values of `t`, then every
coefficient is zero. This is the Vandermonde argument of the film. -/
theorem no_relation_at_distinct_values {K : Type*} [Field K] {n : ℕ} (t : Fin n → K)
    (ht : Function.Injective t) (c : Fin n → K)
    (hc : ∀ i, ∑ j : Fin n, t i ^ (j : ℕ) * c j = 0) : c = 0 := by
  have hdet : (Matrix.vandermonde t).det ≠ 0 := Matrix.det_vandermonde_ne_zero_iff.mpr ht
  apply Matrix.eq_zero_of_mulVec_eq_zero hdet
  funext i
  simpa [Matrix.mulVec, dotProduct, Matrix.vandermonde_apply] using hc i

/-- The three values of `t` used in the film. -/
def filmValues : Fin 3 → ℚ := ![-1, 1 / 2, 3 / 2]

/-- The Vandermonde determinant of the film: `(1/2 + 1)(3/2 + 1)(3/2 - 1/2) = 15/4 = 3.75`. -/
theorem vandermonde_film_values : (Matrix.vandermonde filmValues).det = 15 / 4 := by
  rw [Matrix.det_fin_three]
  simp [Matrix.vandermonde_apply, filmValues]
  norm_num

/-! ## The Khovanov table of T(2,5) and its Euler characteristic -/

/-- Bidegrees `(h, j)` in which the rational Khovanov homology of the torus knot `T(2,5)` has
rank one. This table is an input of the file, quoted from the literature; it is not proved here. -/
def khT25 : List (ℕ × ℕ) := [(0, 3), (0, 5), (2, 7), (3, 11), (4, 11), (5, 15)]

/-- Coefficient of `q^j` in the graded Euler characteristic of a table of rank-one bidegrees. -/
def eulerCoeff (table : List (ℕ × ℕ)) (j : ℕ) : ℤ :=
  ((table.filter (fun p => p.2 = j)).map (fun p => (-1 : ℤ) ^ p.1)).sum

theorem euler_T25_3 : eulerCoeff khT25 3 = 1 := by decide
theorem euler_T25_5 : eulerCoeff khT25 5 = 1 := by decide
theorem euler_T25_7 : eulerCoeff khT25 7 = 1 := by decide
/-- The two entries in quantum degree 11 cancel in the polynomial. -/
theorem euler_T25_11 : eulerCoeff khT25 11 = 0 := by decide
theorem euler_T25_15 : eulerCoeff khT25 15 = -1 := by decide

/-- Outside the degrees 3, 5, 7, 15 every coefficient up to degree 20 is zero. -/
theorem euler_T25_other :
    ∀ j ∈ List.range 21, j ∉ [3, 5, 7, 15] → eulerCoeff khT25 j = 0 := by decide

/-- The alternating sum over the table is `q³ + q⁵ + q⁷ − q¹⁵`. -/
theorem jones_T25 :
    (khT25.map (fun p => (-1 : ℤ[X]) ^ p.1 * X ^ p.2)).sum = X ^ 3 + X ^ 5 + X ^ 7 - X ^ 15 := by
  simp [khT25]
  ring

/-! ## The polygons of table (2.3) -/

/-- The interfaces (slot tori) on the four polygons, from table (2.3) of the paper. An interface
`ij` between seams `i` and `j` is written as the pair `(i, j)`. -/
def polygonSlots : List (List (ℕ × ℕ)) :=
  [[(0, 3), (0, 6), (5, 7), (0, 5)], [(1, 3), (2, 3)], [(1, 4), (1, 7), (4, 6)], [(2, 4), (2, 5)]]

/-- `4 + 2 + 3 + 2 = 11` slot tori. -/
theorem slot_count : (polygonSlots.map List.length) = [4, 2, 3, 2] ∧ polygonSlots.flatten.length = 11 := by
  decide

/-- The eleven slot tori are distinct. -/
theorem slots_nodup : polygonSlots.flatten.Nodup := by decide

/-! ## The torus monodromy around a polygon (Section 2.2 of the paper) -/

/-- The matrix `T(k) = [[k, 1], [-1, 0]]` of one match with twist `k`, up to sign. -/
def T (k : ℤ) : Matrix (Fin 2) (Fin 2) ℤ := !![k, 1; -1, 0]

/-- Omitting signs, the product of the match matrices around each of the four polygons is `-I`:
`(T(2)T(1))² = (T(1)T(2))² = T(1)³ = T(0)² = -I`. Each polygon has one negative match, so the
return map on the torus lattice is the identity. -/
theorem monodromy_products :
    (T 2 * T 1) ^ 2 = -1 ∧ (T 1 * T 2) ^ 2 = -1 ∧ T 1 ^ 3 = -1 ∧ T 0 ^ 2 = -1 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> decide

/-! ## The Euler characteristic count of Proposition 2.3 -/

/-- If `H₁ = H₃ = 0` and `χ = 1 - 0 + b₂ - 0 + 1 = 2`, then `b₂ = 0`. -/
theorem betti_two_zero (b₂ : ℕ) (h : (1 : ℤ) - 0 + b₂ - 0 + 1 = 2) : b₂ = 0 := by omega

/-! ## The sample conic of the matching picture -/

/-- For the sample parameters `c = 1`, `h = 1/2`, the plotted curve
`x² − xy + y² − 2x + 1 = 0` is equation (3.6) of the paper,
`x − 2 = h (x² + y² + c² − c x y − 4)`. -/
theorem conic_sample (x y : ℝ) (h : x ^ 2 - x * y + y ^ 2 - 2 * x + 1 = 0) :
    x - 2 = (1 / 2 : ℝ) * (x ^ 2 + y ^ 2 + 1 ^ 2 - 1 * x * y - 4) := by
  linear_combination (-(1 / 2 : ℝ)) * h

/-! ## The dimension count of the connected-sum step -/

/-- An infinite dimension times any dimension is zero or infinite. -/
theorem top_mul_dichotomy (b : ℕ∞) : (⊤ : ℕ∞) * b = 0 ∨ (⊤ : ℕ∞) * b = ⊤ := by
  rcases eq_or_ne b 0 with rfl | hb
  · left; simp
  · right; exact ENat.top_mul hb

/-- In particular it is never one. -/
theorem top_mul_ne_one (b : ℕ∞) : (⊤ : ℕ∞) * b ≠ 1 := by
  rcases top_mul_dichotomy b with h | h <;> rw [h] <;> simp

/-! ## A computational layer -/

namespace Numeric

/-- Squared trace of the 2 × 2 matrix `[[a, b], [c, d]]` in floating point. -/
def sqTrace (a b c d : Float) : Float := (a + d) ^ 2 / (a * d - b * c)

#eval sqTrace 2 1 1 1          -- 9.000000
#eval sqTrace 6 3 3 3          -- 9.000000
#guard (sqTrace 2 1 1 1 - 9).abs < 1e-9
#guard (sqTrace 6 3 3 3 - 9).abs < 1e-9

/-- Vandermonde product for three values. -/
def vdm (a b c : Float) : Float := (b - a) * (c - a) * (c - b)

#eval vdm (-1) 0.5 1.5         -- 3.750000
#guard (vdm (-1) 0.5 1.5 - 3.75).abs < 1e-9

#eval (polygonSlots.map List.length)       -- [4, 2, 3, 2]
#guard polygonSlots.flatten.length == 11

/-- The curve of the film, `y = (x + √((2 − x)(3x − 2))) / 2`, solves the sample conic. -/
def matchY (x : Float) : Float := (x + Float.sqrt ((2 - x) * (3 * x - 2))) / 2

def conicResidual (x : Float) : Float :=
  let y := matchY x
  x - 2 - 0.5 * (x ^ 2 + y ^ 2 + 1 - x * y - 4)

#guard (conicResidual 1.0).abs < 1e-9
#guard (conicResidual 1.4).abs < 1e-9
#guard (conicResidual 1.8).abs < 1e-9

end Numeric

end ExoticFourSpheres

#print axioms ExoticFourSpheres.squared_trace_formula
#print axioms ExoticFourSpheres.sqTrace_smul
#print axioms ExoticFourSpheres.powers_linearIndependent
#print axioms ExoticFourSpheres.no_relation_at_distinct_values
#print axioms ExoticFourSpheres.jones_T25
#print axioms ExoticFourSpheres.monodromy_products
#print axioms ExoticFourSpheres.top_mul_ne_one
