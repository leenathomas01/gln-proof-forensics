# gln-proof-forensics

Independent AI-assisted structural analysis of [`constantterm/gln`](https://github.com/constantterm/gln): proof dependencies, mathematical bottlenecks, provenance and reproducible audit tools.

> **This is not a verification that any conjecture has been solved.** It studies how a very large Lean library is put together. It does not check that the formal statements mean what their names suggest, and it is not peer reviewed. It is not affiliated with or endorsed by MIT, Andrew Sutherland, Anthropic, OpenAI or the authors of any repository studied here.

## Background

On 29 December 2026 an anonymous account published `constantterm/gln`: about 129,500 Lean files and 18.3 million lines, with 29 headline theorems whose names cover Langlands reciprocity for GL(n) over number fields, the Riemann hypothesis (RH) and much else. It came with almost no explanation: a two-line README, and one comment in all of the proof files.

Andrew Sutherland (MIT) is [independently checking](https://math.mit.edu/~drew/gln/) that Lean's kernel and other checkers accept the proofs. When we last read his page (updated 29 December 2026, 06:34 UTC), 4 of 8 checks had passed, 2 were running, 2 had given no verdict, and nothing had been rejected. His page says plainly that whether the statements say what their names suggest is a separate question.

We asked four questions:

1. **Provenance:** does the code reuse earlier published work?
2. **Method:** how does it prove RH, and is that one of the known AI-assisted proofs?
3. **Structure:** what does the RH proof really depend on, as opposed to import?
4. **Shared machinery:** do the other headline results rest on the same idea?

## Key findings

**Observed** (computed, and reproducible from this repository)

| Finding | Number | Out of |
|---|---|---|
| Reuse of the [Alpöge–Anonymous–Claude release](https://github.com/AndrewVSutherland/alpoge-anon-claude) in `ZilberPink` | 98.7% | 9,111 qualifying long lines, names ignored |
| The same in `AbcConjecture` | 94.1% | 32,499 lines |
| The same in `AbelianVarieties` | 8.5% | 35,930 lines |
| The same in every other folder | under 1% | per folder |
| The same in the files behind RH | 0.0% | 8,551 lines |
| Repository declarations the RH proof uses | 17,595 in 530 files | 109,505 including Lean and Mathlib |
| Headline results whose proof uses `Seed.claim` | 26 | 29 |
| Headline results whose proof uses the RH theorem | 25 | 29 |
| Reciprocity declarations that use the seed, directly or not | 51,821 (3.0%) | 1,753,030 |
| Reciprocity declarations reachable only through `ArtinAllFields.EF.heads` | 628,750 (35.9%) | 1,753,030 |

"Reciprocity" here means `Results.galois_to_automorphic`.

- The RH proof uses none of the code matched to the earlier release, and only Lean's three standard axioms.
- RH rests on one combinatorial theorem, `GaussianFoundations.Seed.claim`, which is not about primes. Roughly: two crossing wires cannot be cheaply imitated by flat networks. [Exact statement](docs/seed-claim.md).
- For RH the seed is a true bottleneck: there is a single route to it. For reciprocity it is a shared ingredient with several routes, some avoiding RH.
- `heads`, a separate block, never uses the seed. Read at face value, it asserts Artin's holomorphy conjecture, Dedekind's conjecture, and base change and automorphic induction for arbitrary extensions of number fields.

**Interpretation** (our reading, not established)

- The bridge from the seed to primes: crossing cost → a cost for matrices over a number field → a non-degenerate geometry → objects on which primes act → a bound on primes → RH. The seed supplies non-degeneracy and the product formula supplies the arithmetic. [Step by step](docs/findings.md#3-from-the-seed-to-the-primes).
- The seed looks conceptually related to a different crossing theorem in the earlier release. The two have different statements and proofs.
- The RH code did not match that release, and its structure does not resemble published descriptions of the other two AI-assisted RH proofs. It may be a third route. We did not compare it with OpenAI's code or with Alpöge's original November files.
- Nothing here identifies the author.

## Four ideas worth keeping apart

| Term | Meaning | Can this graph show it? |
|---|---|---|
| Reachability | This proof uses X somewhere | Yes |
| Dominator (bottleneck) | Every dependency path from the result to X passes through D | Yes |
| Mathematical necessity | No proof could avoid X | No |
| Novelty | X was not previously known | No |

If any used lemma were false, the proof as written would fail. That is true of every lemma, so it does not make one special. Block size is not evidence of novelty either.

## How it was done

1. **Blind sampling** of the statements file and of random proofs, with a fixed seed.
2. **Code similarity**, by exact lines and then with every identifier masked, against the earlier release and a control.
3. **Dependency extraction** from Sutherland's published export of the finished proof terms: 1.71 billion lines, 2,314,919 declaration groups, 179,314,745 dependencies.
4. **Validation**: the download's SHA-256 matched the published value, and the dependencies of 828 declarations matched, exactly, what Lean reports from files we compiled ourselves.

Details: [methodology](docs/methodology.md) · [findings, with declaration names and source links](docs/findings.md) · [what we got wrong along the way](docs/corrections.md)

## Reproduce

Published on 29 December 2026. Download from [release v0.1.0](https://github.com/leenathomas01/gln-proof-forensics/releases/tag/v0.1.0):

| File | Size | SHA-256 |
|---|---|---|
| [gln-dependency-graph.tar](https://github.com/leenathomas01/gln-proof-forensics/releases/download/v0.1.0/gln-dependency-graph.tar) | 154 MB | `564bc1dae8526eff15cf2af63336f0d175245f4923b937a9504a7ca6af735431` |
| [gln-graph-tools.zip](https://github.com/leenathomas01/gln-proof-forensics/releases/download/v0.1.0/gln-graph-tools.zip) | 21 KB | `aca0f1e4d35a306c1c9b57d166f6a193814aa03d749118c418b5bee918779d0a` |

Needs `g++`, `zstd`, Python 3 and `numpy`, and about 1.3 GB of disk. From a clone of this repository:

```sh
curl -LO https://github.com/leenathomas01/gln-proof-forensics/releases/download/v0.1.0/gln-dependency-graph.tar
sha256sum -c --ignore-missing SHA256SUMS.txt
tar -xf gln-dependency-graph.tar && cd gln-dependency-graph/graph
zstd -d --long=27 --rm *.zst
g++ -O2 -o trace ../../tools/trace.cpp && ./trace | diff - ../../reports/bottlenecks.txt && echo reproduced
python3 ../../tools/rh_report.py
```

The release files are a frozen snapshot of the first package. The scripts in `tools/` here are the maintained ones, and differ in two ways:

- **`rh_report.py` is corrected.** The archived copy counts some of Lean's own helper declarations as repository code, so it prints 30,196 declarations in 2,210 files. The correct figures are 17,595 in 530, as reported here. The graph data is unaffected.
- **More is included.** The sampling, style and validation scripts, and the reports for sampling, similarity, validation, RH and explicit paths, are only in this repository.

The graph records which declaration uses which. It holds no proof terms, so it cannot re-check a proof. Rebuilding it from the export is covered in [methodology](docs/methodology.md#rebuilding-the-graph).

## What is here

- `docs/`: findings, methodology, the seed statement and corrections
- `reports/`: raw outputs behind every number above
- `tools/`: parser, graph tools, sampling, similarity and validation scripts
- `PROVENANCE.txt`, `SHA256SUMS.txt`: exact revisions and checksums

## Limitations and open questions

- Statement meaning was not audited. Most of the 37,779-line statements file uses the author's own definitions.
- The graph was validated on 828 declarations, not all of them.
- Declarations were matched to files by a text scan, so per-file counts are approximate.
- Similarity was tested against three codebases only. OpenAI's was not one of them.
- No systematic literature review was done.

Open questions we would most like experts to settle:

1. Is `Seed.claim` true, new and correctly read?
2. Do the cost and geometry steps say what we think they say?
3. Do the definitions under `ArtinAllFields.EF.heads` faithfully express Artin's conjecture and general base change?
4. How close are the two crossing theorems, mathematically?

## Disclosure and licensing

The analysis, scripts and text were produced by Claude, an AI model made by Anthropic, directed and questioned by the repository owner. That is a potential conflict of interest: some of the earlier work studied here was itself produced with Claude. The raw reports are included so that readers can check the conclusions for themselves.

Third-party material (short Lean excerpts, declaration names and sampled source lines) comes from Apache-2.0 projects; see [NOTICE](NOTICE). No licence has been chosen yet for the original content of this repository.
