# Methodology

Run graph scripts from the unpacked `graph/` folder. Scripts that read source code take `GLN` (a `gln` checkout) and `CMP` (a folder holding `aac`, `sernau` and `lcrh`, the comparison repositories) as environment variables. Revisions are in [`PROVENANCE.txt`](../PROVENANCE.txt).

## Blind sampling

`tools/blind_sample.py` counts Mathlib names in the statements file, then draws 10 theorems from the files behind RH with a fixed seed (20261229). `tools/style_stats.py` compares comment density, line length and tactic use. These checks guided the investigation. They do not establish correctness.

## Code similarity

- **Exact** (`tools/overlap_exact.py`): lines of at least 70 characters, whitespace normalized. Its "identical files" column mostly reflects files that contain only imports, so ignore it.
- **Rename-proof** (`tools/overlap_renameproof.py`): every identifier is replaced by `x`. Only lines of at least 90 characters that keep at least 22 other symbols count. Percentages are of those qualifying lines, not of all code.
- **Control:** `lsernau/grh-lean`. It is much smaller than the December release (about 10,500 distinct masked lines against 262,000), so it is a weak control for chance matches.

A match shows shared text. It does not show direction or authorship. A non-match does not rule out a shared idea.

## Rebuilding the graph

Not needed for the results above. It streams a 12.2 GB file that expands to 99.7 GB, and needs about 16 GB of temporary disk. It took about 20 minutes on 2 cores.

```sh
g++ -O3 -march=native -o parse tools/parse_export.cpp
curl -s https://math.mit.edu/~drew/gln/exports/Results-solution.ndjson.zst \
  | tee >(sha256sum > sha.txt) | zstd -dc --long=31 | ./parse   # names.tsv, decls.tsv, exprs.bin
g++ -O2 -o compact tools/compact_graph.cpp && ./compact         # dn.tsv, edges.bin, off.bin, nt.bin
git clone https://github.com/constantterm/gln
git -C gln checkout 9924a353b78b2920c20fdf585ae0e302d6206451
python3 tools/index_sources.py gln                              # sources.tsv
```

For each declaration, the parser walks the full expression of its type and value and records every constant it meets. An inductive type is grouped with its constructors and recursors into one node, which is why we say "declaration groups".

`dn.tsv` line *i* (from 0) is node *i*: kind, name, aliases. Node *i* uses `edges.bin[off[i] .. off[i+1]]`, and the first `nt[i]` of those already occur in its statement.

## How direction was checked

An edge A → B means A uses B.

- **Order:** the export lists every declaration after the ones it uses. All 179,314,745 edges point backwards in that order (`forward-edges 0` in [`bottlenecks.txt`](../reports/bottlenecks.txt)).
- **Independent source:** we compiled 29 modules with Lean and asked Lean's own API for each declaration's constants (`tools/lean_edges.lean`). All 828 theorems, definitions and opaques found in both agreed exactly, over 45,513 dependencies. Another 402 compiled declarations were not in the export. ([report](../reports/validation-against-lean.txt))
- **By eye:** `Main.riemann` is defined as `(Join.weilBound ℚ).zeta`, and the graph shows the same.

To repeat the second check, build any modules in a Lake project on the pinned Lean and Mathlib, then run `lake env lean --run tools/lean_edges.lean Module.A,Module.B lean_edges.tsv` and, from `graph/`, `python3 ../../tools/validate_against_lean.py lean_edges.tsv`.

## How bottlenecks were computed

D **dominates** X, relative to a result R, if every path from R to X passes through D. `tools/trace.cpp` computes immediate dominators in one pass, which works because the graph has no cycles. "Reachable only through D" is the size of D's dominated subtree.

The seed's routes were also checked by deletion:

- For RH, removing `instFirstChargedBitModelsExist` makes the seed unreachable.
- For the 26 headline results, the seed stays reachable after removing RH and the prime bound, or after removing `instFirstChargedBitModelsExist` alone. It becomes unreachable once all three of its direct users are removed.

## Where each number comes from

| Numbers | Command | Report |
|---|---|---|
| RH closure, axioms, files | `tools/rh_report.py` | `rh-closure.txt` |
| Bottlenecks, share using the seed | `tools/trace.cpp` | `bottlenecks.txt` |
| All 29 results (about 10 minutes) | `tools/results_table.py` | `results-table.txt` |
| `heads` and per-namespace counts | `tools/zones.cpp Results.galois_to_automorphic` | `zones-galois_to_automorphic.txt` |
| Explicit paths | `tools/paths.py` | `dependency-paths.txt` |
| Similarity | `tools/overlap_*.py` | `overlap-*.txt` |
