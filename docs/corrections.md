# What we got wrong along the way

The findings were revised several times. These are the corrections that changed a conclusion.

| We first said | What changed it | Now |
|---|---|---|
| The repository matches none of the earlier AI-assisted work | We had overlooked the December release. A comment led us to it, and a line-by-line comparison followed | Two folders match it almost entirely. The RH code does not |
| RH involves 649 files | That counted imports, not use | 530 files are actually used |
| 26 results "depend on that same step", so the seed is the key to the library | Dominator analysis | True as reachability, but only 3% of the declarations behind reciprocity use the seed. It is a bottleneck for RH only |
| `ArtinAllFields.EF.heads` "may be largely known mathematics" | Reading its formal statement | It asserts Artin's conjecture and general base change, far beyond the known literature if the definitions are faithful |
| The packaged `rh_report.py` was ready to use | A re-run while preparing this repository | It counted Lean's own private helpers as repository code. Fixed here. Reported numbers came from another script and did not change |

Two habits helped: checking dependencies in finished proof terms instead of source text, and asking separately whether something is used, unavoidable in this proof, unavoidable in any proof, or new.
