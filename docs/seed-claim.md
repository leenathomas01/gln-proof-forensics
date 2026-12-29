# The exact statement of `Seed.claim`

Verbatim excerpt from [`PlanarCrossing/Defs.lean`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Defs.lean), revision `9924a35`, Apache-2.0. The helper lemma `ofInt_apply` and the definition `Rounds`, which this statement does not use, are left out.

```lean
variable {ι : Type*}

def ofInt (K : Type*) [IntCast K] (Z : ι → ℤ) : ι → K := fun i => Z i

def Near (ε : ℝ) (𝓕 : Finset (ι → ℤ)) (v : ι → ℝ) : Prop :=
  ∃ u ∈ Submodule.span ℝ (ofInt ℝ '' (𝓕 : Set (ι → ℤ))), ∀ i, |v i - u i| ≤ ε

def nearSpan (K : Type*) [Field K] (ε : ℝ) (𝓕 : Finset (ι → ℤ)) : Submodule K (ι → K) :=
  Submodule.span K (ofInt K '' {Z | Near ε 𝓕 (ofInt ℝ Z)})


def crossing (N : ℕ) (x : Fin 4 → Fin N) : ℤ := if x 0 = x 2 ∧ x 1 = x 3 then 1 else 0

def IsSquare {N : ℕ} (ab bc cd da ac bd : ℕ) (F : (Fin 4 → Fin N) → ℤ) : Prop :=
  ∃ (A : Fin N → Fin da → Fin ab → Fin ac → Bool) (B : Fin N → Fin ab → Fin bc → Fin bd → Bool)
    (C : Fin N → Fin bc → Fin cd → Fin ac → Bool) (D : Fin N → Fin cd → Fin da → Fin bd → Bool),
    ∀ x, F x = ∑ i, ∑ j, ∑ k, ∑ l, ∑ p, ∑ q,
      if A (x 0) l i p ∧ B (x 1) i j q ∧ C (x 2) j k p ∧ D (x 3) k l q then 1 else 0

def IsThin (δ : ℝ) (k : ℕ) (F : (Fin 4 → Fin (2 ^ k)) → ℤ) : Prop :=
  ∃ (θ : ℝ) (ab bc cd da ac bd : ℕ), 0 ≤ θ ∧ θ ≤ 1 ∧ IsSquare ab bc cd da ac bd F ∧
    (ab : ℝ) ≤ 2 ^ ((θ + δ) * k) ∧ (cd : ℝ) ≤ 2 ^ ((θ + δ) * k) ∧
    (bc : ℝ) ≤ 2 ^ ((1 - θ + δ) * k) ∧ (da : ℝ) ≤ 2 ^ ((1 - θ + δ) * k) ∧
    (ac : ℝ) ≤ 2 ^ (δ * k) ∧ (bd : ℝ) ≤ 2 ^ (δ * k)

def CrossingBuilt : Prop :=
  ∀ δ : ℝ, 0 < δ → ∀ C : ℝ, ∀ᶠ k : ℕ in Filter.atTop, ∃ 𝓕 : Finset ((Fin 4 → Fin (2 ^ k)) → ℤ),
    (𝓕.card : ℝ) ≤ 2 ^ (δ * k) ∧ (∀ F ∈ 𝓕, IsThin δ k F) ∧
    ofInt ℚ (crossing (2 ^ k)) ∈ nearSpan ℚ (2 ^ (-(C * k))) 𝓕

def Claim : Prop := ¬ CrossingBuilt
```

The theorem is [`GaussianFoundations.Seed.claim : Claim`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Main.lean#L17).

## Faithful summary (ours, not the author's)

Let N = 2^k. The **crossing tensor** X(a, b, c, d) is 1 when a = c and b = d, and 0 otherwise.

A **thin square** with slack δ is an integer tensor that counts the labelings of a square network with a, b, c, d at its corners. For some θ between 0 and 1:

- two opposite sides carry at most N^(θ+δ) labels each
- the other two sides carry at most N^(1−θ+δ) labels each
- each diagonal carries at most N^δ labels

Each corner's rule is a yes/no function of its own index and the labels on its edges.

**`CrossingBuilt`** says: for every δ > 0 and every real C, for all large k there is a family of at most N^δ thin squares such that X lies in the rational span of all integer tensors within N^(−C), entry by entry, of the family's real span.

**`Claim`** is the negation of `CrossingBuilt`.

## How it is proved (interpretation)

[`claim_of`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Compression/Diagonal.lean#L58) assumes `CrossingBuilt` and combines it with a universal system, sorting networks and a packing step. It ends by finding an integer strictly between −1 and 0. We read this as a diagonal argument in the style of computational complexity: cheap crossings would let flat networks simulate a universal machine well enough to contradict themselves.
