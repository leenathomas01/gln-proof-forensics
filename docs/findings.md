# Findings

Source links point to `constantterm/gln` at revision `9924a35`. Each section separates what was **observed** from how we **interpret** it.

## 1. Provenance

**Observed**

- The proof files contain one comment, at [`Adelic/Defs.lean` line 10](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/Model/Adelic/Defs.lean#L10). It names "Alpöge–Anonymous–Claude" and a "Number Theory of Everything".
- With identifiers masked, 98.7% of qualifying long lines in `ZilberPink` and 94.1% in `AbcConjecture` also occur in the [Alpöge–Anonymous–Claude release](https://github.com/AndrewVSutherland/alpoge-anon-claude). For `AbelianVarieties` it is 8.5%, and for every other folder under 1%. A control codebase matched 0.0% throughout. ([report](../reports/overlap-renameproof.txt))
- Without masking, exact line matches are lower: 27.2%, 19.4% and 7.8%. That is consistent with renaming. `AlgebraicGeometry` is next at 3.9%. ([report](../reports/overlap-exact.txt))
- Those folders are used by the headline results: the inherited crossing theorem supports `section_conjecture_theorem` and `weights_zero_one_iff_abelian_varieties`.

**Interpretation**

- These folders were very probably derived from that release or share a source with it. The release is public under Apache-2.0, so this says nothing about who made the new repository.

## 2. What the RH proof depends on

**Observed** ([report](../reports/rh-closure.txt), [bottlenecks](../reports/bottlenecks.txt))

- [`GaussianFoundations.Main.riemann`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/RiemannHypothesisAndCodes.lean#L9) proves Mathlib's own `RiemannHypothesis`, so that statement does not rest on the author's definitions.
- It uses 109,505 declaration groups in all, 17,595 of them from the repository, in 530 files. All but 5 are in `GaussianModel/Foundations`. File imports would suggest 649 files.
- Its axioms are `propext`, `Quot.sound` and `Classical.choice`.
- The inherited theorem `AbcFoundations.Diagonal.diagonal` is not used.
- Every path to the seed passes through this chain:

| Step | Declaration | Declarations reachable only through it |
|---|---|---|
| 1 | `Main.riemann` | 109,505 |
| 2 | [`Join.weilBound`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean#L18) | 28,598 |
| 3 | [`instFirstChargedBitModelsExist`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean#L14) | 7,581 |
| 4 | [`Seed.claim`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Main.lean#L17) | 4,105 |

(Counts include Lean and Mathlib. All names are in the `GaussianFoundations` namespace.)

## 3. From the seed to the primes

**Observed:** these declarations exist and are linked in this order. **Interpretation:** the plain-language column.

| Declaration | Our reading |
|---|---|
| [`Seed.claim`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Main.lean#L17) | Crossing wires cannot be built cheaply from flat networks. [Exact statement](seed-claim.md) |
| [`exists_rows`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/CostComplexityMeasures/SupportingFunctionalsPrice/Main.lean#L28) | So a consistent price exists where crossing pairs cost at least 1+γ and flat pairings at most 1 |
| [`ComplexityMeasureFamily`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/CostComplexityMeasures/Defs.lean#L106) | Costs for matrices over a field, one per absolute value. The field `lower` keeps the strict inequality |
| [`product`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/CostComplexityMeasures/Defs.lean#L112) | Local costs add up to a global bound. The product formula enters here, through `Coeffs.Covers.integral` |
| [`ratios_pos`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Cube/Volumes/SwapDisplacement.lean#L111), [`hasVolumes`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Cube/Volumes/Main.lean#L145) | The strict inequality makes a constant positive, so the geometry does not collapse |
| [`exists_initialGateStructure`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Cube/InfinitelyManySites/Main.lean#L47) | A limit over more and more primes gives one structure for the number field, with a divisor for each prime and one for infinity |
| [`exists_code`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Theta/Main.lean#L16), [`Code`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Defs/Code.lean#L25) | A family A(z) with A(z·p) ≈ A(z) modulo p, so primes act as translations |
| [`IsBump.weil`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Orbits/Theorems.lean#L22), [`codesGiveWeil`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Orbits/Main.lean#L11) | Counting orbits bounds a weighted sum over primes |
| [`Join.weilBound`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/Assembly/RiemannHypothesis.lean#L18) | The bound, for every number field, from which RH follows |

`codesGiveWeil` does not depend on the seed. It is conditional on a suitable code existing, and the seed is part of what supplies one. The planar theorem therefore does not encode primes. It supplies non-degeneracy.

## 4. Do the other headline results share it?

**Observed** ([all 29 results](../reports/results-table.txt))

- 26 of 29 use the seed. The exceptions are `periodRings`, `arthurForm` and `genericTempered`.
- 25 of 29 also use `Main.riemann`. The other, `points_are_zeros_definition`, uses `Join.weilBound`.
- For `shtukas_definition` the seed is already used by the statement, not only by the proof.
- Three declarations use the seed directly: `instFirstChargedBitModelsExist` and two in [`HardSubspace/Cost`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/MaassForms/HardSubspace/Cost/Main.lean#L77).
- For `galois_to_automorphic`, 51,821 of 1,753,030 declarations use the seed. Cutting RH and the prime bound still leaves routes to it.

**Interpretation:** for the wider library the seed is a shared ingredient. It is not evidence that reciprocity "comes from" RH or from the seed.

## 5. The `heads` block

**Observed**

- [`ArtinAllFields.EF.heads`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ArtinConjecture/AllFields/EveryField/Main.lean#L19) is the sole gateway to 628,750 of the 1,753,030 declarations behind `galois_to_automorphic`, and does not use the seed. ([report](../reports/zones-galois_to_automorphic.txt))
- Its statement combines two definitions:
  - [`ArtinGalois.Head.Main`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ArtinConjecture/GaloisFields/Statements/MainTheorems/ArtinDedekind.lean#L15) includes `ArtinAll` (every nontrivial irreducible complex Galois representation over a number field has an entire L-function) and `DedekindAll` (ζ_K/ζ_F is entire for every extension K/F).
  - [`ArtinAllFields.EF.Head`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/ArtinConjecture/AllFields/EveryField/Statement.lean#L4) asserts `StrongArtin`, `Induction` and `BaseChange` over every number field F and every extension K/F, with no Galois or solvability condition in that definition.

**Interpretation**

- If those definitions mean what their names say, this block claims results far beyond the known literature, where base change for GL(n) is established mainly for solvable extensions and Artin's conjecture is open in general. We did not audit the definitions.

## 6. Two crossing theorems

**Observed:** the same condition, `x 0 = x 2 ∧ x 1 = x 3`, appears in the seed and in the inherited abc code. There, [`RatedCrossingExpansion`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/DiagonalArgument/RatedStatements.lean#L27) and a routing statement together give a contradiction in [`Diagonal.diagonal`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/AbcConjecture/Foundations/DiagonalArgument/Main.lean#L19). The statements and proofs differ, and neither theorem uses the other.

**Interpretation:** this suggests a shared idea. It does not establish descent or common authorship.
