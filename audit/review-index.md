# File index and integrity review for v0.1.0

## Contents

1. [Published assets](#published-assets)
2. [Frozen-source replay](#frozen-source-replay)
3. [Repository and publication files](#repository-and-publication-files)
4. [Research, proofs and evidence](#research-proofs-and-evidence)
5. [Programs and tests](#programs-and-tests)
6. [Review limits](#review-limits)

## Published assets

GitHub published research prerelease v0.1.0 on December 8, 2026 at 22:06:30 UTC. The public tag resolves to commit `adf7b6e818fb019e15e4b1148a9f7433ab6781fb`, tree `84ff1d27608a74d17392bf721dde90b229dd8e80`. The four downloaded attachments matched the four digests reported by GitHub. The last row authenticates the bytes of the checksum manifest against the digest observed in the release API. [Public release](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/tag/v0.1.0) · [Pinned tree](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/adf7b6e818fb019e15e4b1148a9f7433ab6781fb) · [Release metadata](https://api.github.com/repos/0thernes/dales-zelazko-exterior-tower/releases/474396147)

| Uploaded asset | Bytes | SHA-256 |
|---|---:|---|
| `dales-zelazko-exterior-tower-0.1.0.zip` | 520535 | `396118fe2aebaa17e1f20082880fc7894729f73278e1aa49ae668e76d829f012` |
| `tower.pdf` | 97997 | `e77f887f1735c2f5aad777101155f94f9a4a461de08d8db51bc9965f472bf156` |
| `generator-changes.pdf` | 87347 | `3d06c3399ab8e89ba0807a32f04a2b7bd0ba21ae9777340fdb5124001ac7d126` |
| `SHA256SUMS.txt` | 269 | `141c0c033ee0e16e8f61830674efad7f46c8c0964600a3aa0a1296ee44cccc89` |

From a checkout containing the checker and the historic commit, download the four uploaded assets and verify them locally. The checker uses Python's standard library and Git. Once the assets and Git objects are present, verification runs offline.

```sh
gh release download v0.1.0 --repo 0thernes/dales-zelazko-exterior-tower --dir release-0.1.0
python tools/check_release.py release-0.1.0
```

The ZIP's revision comment, all 62 file paths and bytes (828,602 uncompressed bytes), and all 18 directory entries matched the pinned Git tree. Each separate PDF matched its Git blob. The checker passed on Windows with CPython 3.9 and 3.12. Nine disposable negative controls were rejected. Six exercised the archive comparison directly by changing a blob, omitting a file, adding a file, duplicating a name, adding content to a directory, or replacing the commit comment. Three exercised the command by removing a PDF, changing its contents, or changing a PDF together with its manifest entry. [Verifier](../tools/check_release.py)

## Frozen-source replay

The tables below enumerate all 62 files. In a temporary directory populated from the frozen blobs, CPython 3.12 passed the 10 historical unit tests. The Rust-backed verifier regenerated the finite-model JSON byte-for-byte. The archived tower-radius CLI regenerated its certificate byte-for-byte. The singlet oracle agreed on 8,190 coordinates and 12 maxima. The complex tensor check passed for 5,460 coefficient pairs. The agent-context checker compared its generated result with the frozen inputs. Bash accepted the replay script's syntax.

Both TeX builds started with their output PDF absent. Running the two Tectonic commands in the frozen Makefile with their respective `SOURCE_DATE_EPOCH` values (1796688000 and 1796716800) reproduced the two PDF digests above. All 11 PDF pages had extractable text. The PNG passed its integrity check and decoded to 2728 × 1331 RGBA pixels.

The 59 text files decoded as UTF-8 with LF line endings and contained 7,306 physical lines. All 12 Python modules parsed. Both YAML files, the citation metadata, the Lean TOML and both JSON files parsed. A scan of simple inline Markdown file destinations in the Markdown, Cursor and llms.txt files found 126 references resolving within the frozen tree. Its sole remaining match was the literal `[name](url)` syntax example in the owner's build standard. The navigation scan covered file paths, excluding external destinations and section identifiers. Text line totals describe the scope of the encoding scan.

## Repository and publication files

| Frozen path | Lines | Additional coverage or content |
|---|---:|---|
| `.cursor/rules/build-standard.mdc` | 6 | Both relative instruction links resolved. |
| `.editorconfig` | 11 | Editor configuration included in ZIP. |
| `.gitattributes` | 3 | LF convention agreed with all frozen text blobs. |
| `.github/ISSUE_TEMPLATE/research-correction.yml` | 42 | Parsed issue-form YAML. |
| `.github/workflows/ci.yml` | 35 | Parsed workflow YAML. Previous hosted run IDs appear in the hardening record. |
| `.gitignore` | 11 | Ignore rules included in ZIP. |
| `AGENTS.md` | 15 | Checked as an input to the aggregate agent context. |
| `CHANGELOG.md` | 5 | The 0.1.0 heading and date matched the public release. |
| `CITATION.cff` | 12 | Parsed YAML and compared version and release date. |
| `CLAIMS.md` | 18 | Scanned local evidence destinations. |
| `CLAUDE.md` | 1 | The agent instruction pointer resolved. |
| `CODE_OF_CONDUCT.md` | 5 | Included in archive and navigation scan. |
| `CONTRIBUTING.md` | 13 | Contributor instructions included in navigation scan. |
| `GEMINI.md` | 1 | The agent instruction pointer resolved. |
| `LICENSE` | 202 | Licence text matched the Git blob. |
| `Makefile` | 17 | Replayed verification tools and both paper build recipes. |
| `NOTICE.md` | 7 | Attribution notice matched the Git blob. |
| `README.md` | 54 | Scanned local destinations in the research index. |
| `SECURITY.md` | 7 | Reporting guide included in ZIP. |
| `SUPPORT.md` | 9 | Scanned local support references. |
| `audit/hardening.md` | 34 | Prior execution record included in navigation scan. |
| `audit/referee.md` | 136 | Source-manuscript referee report included in navigation scan. |
| `audit/replay.md` | 49 | Upstream Lean replay account included in navigation scan. |
| `audit/standards.md` | 187 | Compared frozen record with published tag and assets. Later closure is in the current standards audit. |
| `docs/build-standard.md` | 1742 | Context input included the documented link-syntax example. |
| `llms-full.txt` | 1758 | Regenerated context matched both frozen source files. |
| `llms.txt` | 9 | All listed local destinations resolved. |

## Research, proofs and evidence

| Frozen path | Lines or size | Additional coverage or content |
|---|---:|---|
| `data/tower-radius-certificate.json` | 13 | Parsed and regenerated exactly with the default CLI. |
| `evidence/finite-models.json` | 120 | Parsed and reproduced with the Python and Rust calculations. |
| `evidence/lean-replay-module.log` | 24 | Inspected historical module-build log. |
| `evidence/lean-replay.log` | 31 | Inspected historical literal statement guard and axiom output. |
| `evidence/phase-lean.txt` | 8 | The recorded SHA-256 matched the frozen phase lemma. |
| `lean/PhaseBound.lean` | 111 | Cross-checked source hash against the recorded local Lean receipt. |
| `lean/README.md` | 13 | Local proof overview included in navigation scan. |
| `lean/lakefile.toml` | 11 | Parsed the project manifest, including its Mathlib revision. |
| `lean/lean-toolchain` | 1 | Version 4.35.0 agreed with the archived phase receipt. |
| `paper/singlet-projections.png` | 156197 bytes | Checked PNG integrity and decoded all pixels. |
| `paper/tower.pdf` | 6 pages | Text extraction, separate asset comparison and byte-identical rebuild. |
| `paper/tower.tex` | 360 | Built with the first fixed timestamp. |
| `papers/generator-changes/Balance.lean` | 40 | Source identity checked against the frozen Git blob. |
| `papers/generator-changes/generator-changes.pdf` | 5 pages | Text extraction, separate asset comparison and byte-identical rebuild. |
| `papers/generator-changes/generator-changes.tex` | 297 | Built with the second fixed timestamp. |
| `research/computation.md` | 197 | Scanned local references in the computation note. |
| `research/generator-index.md` | 46 | Scanned local references in the generator claim ledger. |
| `research/pdf-audit.md` | 184 | Scanned local references in the source-paper audit. |
| `research/positive.md` | 111 | Scanned local references in the positive-results note. |
| `research/proof-route.md` | 111 | Scanned local references in the proof-route analysis. |
| `research/singlet-windows.md` | 57 | Checked the related finite predictions through degree 12. |

## Programs and tests

| Frozen path | Lines | Additional coverage or content |
|---|---:|---|
| `src/dimer_window.py` | 44 | Parsed and exercised by the historical dimer tests. |
| `src/tower_radius.py` | 86 | Default CLI regenerated the archived rational certificate. |
| `src/word_index.py` | 53 | Parsed and exercised by the historical word-index tests. |
| `tests/test_dimer_window.py` | 64 | Executed in frozen test discovery. |
| `tests/test_generator_changes.py` | 107 | Executed in frozen test discovery. |
| `tests/test_tower_radius.py` | 97 | Executed in frozen test discovery. |
| `tests/test_word_index.py` | 76 | Executed in frozen test discovery. |
| `tools/agent_context.py` | 29 | Verified the frozen context against its input files. |
| `tools/plot_singlet.py` | 104 | Python parsed and its distributed image decoded. |
| `tools/replay.sh` | 68 | Bash syntax check passed. The logs record earlier Lean execution. |
| `tools/singlet_check.py` | 68 | Closed form agreed on every word of lengths 1 through 12. |
| `tools/tensor_check.py` | 65 | Executed its complex tensor coefficient check. |
| `tools/verify.py` | 225 | Regenerated frozen JSON with its Rust comparison enabled. |
| `tools/window.rs` | 96 | Compiled with checked overflow and validated all 8,190 word coordinates. |

## Review limits

The index establishes byte identity for the complete historic release and records additional work for the named files. The mathematical conclusions retain the evidence levels in their claim ledger. In particular, a PDF rebuild tests typesetting reproducibility, and the finite checks cover their enumerated domains. The historical Lean logs provide the kernel evidence cited above. This release check did not rerun either Lean build. Independent expert review, global priority and 3,000 comprehensive semantic reviews remain open. Later files and revisions require their own coverage record. [Historical claim ledger](https://github.com/0thernes/dales-zelazko-exterior-tower/blob/adf7b6e818fb019e15e4b1148a9f7433ab6781fb/CLAIMS.md)
