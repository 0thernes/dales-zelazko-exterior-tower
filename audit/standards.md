# Research and build standards audit

**Review date:** December 8, 2026. **Scope:** the [0thernes research repository](https://github.com/0thernes/dales-zelazko-exterior-tower) and its supplied sources. The initial working-tree checks, clean public restore and hosted checks described here used different revisions. The [hardening record](hardening.md) ties outcomes to each snapshot. The [owner-authored standard](../docs/build-standard.md) defines the checks for all 90 identifiers.

## Contents

1. [Source identity and credit](#source-identity-and-credit)
2. [Research evidence](#research-evidence)
3. [Checks performed](#checks-performed)
4. [Repository items A01–A45](#repository-items-a01a45)
5. [Verification items B01–B45](#verification-items-b01b45)
6. [Findings](#findings)

## Source identity and credit

The earlier provenance comparison examined `I:\White Papers` and `I:\All GH Repos\Repo Checklist`. The four named standards on that drive matched the copies supplied from Downloads. The current research checkout, papers and seven verified inputs are under the owner's Z: workspace. The input directory is the checkout's sibling `Dales-Zelazko-Inputs`. The two conversation notes were read as methodological suggestions. In particular, a counterexample must meet every hypothesis, and provenance should distinguish the original authors' work from work performed here.

| Source | SHA-256 of supplied bytes |
|---|---|
| dales-zelazko-disproof.pdf | `df817faf1a5d0d5c7c85630084d50f70d33199c4868fbf994416f5d5816e0c7d` |
| Listen.txt | `2ecd7a3e3056f52cecef02bba8cdd8d6e96adac4824dd97f28541ddc8c68eda8` |
| This too.....different angle but importa.txt | `91ec83c2e2717354292502fd2f47dad56b865542d0cdb2519e77e05d873aaa2e` |
| DEFENSIBLE_INDEPENDENT_AI_RESEARCH_PLAYBOOK.md | `3249b8873f17c4ee06be09040ace6f17e029ec074438945ed954c0f6a9b00254` |
| GEMINI_INDEPENDENT_SCIENTIST_VERIFICATION_PLAYBOOK.txt | `71566e6b2a8a529cb927671b8b085f326eefbe0732cf06922d0e903011d13dac` |
| build-standard.txt | `602a9556484342df1c5543492521cb3912277bf09b9d4fbf70a152bc0ee5b752` |
| build-standard-prompt.md | `751b5db7da9570f56d0159466b92e7fa09f1a69c8e86093748188266eb79745a` |

`docs/build-standard.md` reproduces Alex Donahue's *Build Standard for LLMs*, v1.2.0, November 24, 2026, from the SSD, SHA-256 `0596a0cdb31f9c33f84604ab48828a2a22d881188cdbfc6de36965747940f6df`. It carries the owner's existing CC BY 4.0 licence. The same text appears as the second part of the generated context. [Licence terms](https://creativecommons.org/licenses/by/4.0/)

A read-only GitHub search found this target in two 0thernes catalog mirrors. The entries record problem metadata. The proof pull request belongs to the Left to Solve project. [Catalog snapshot](https://github.com/0thernes/unsolved-mathematics/blob/83fb1493aa44848240788b2f2eeeebca9857a328/docs/external/programs/community-proposals.md) · [Proof pull request](https://github.com/lefttosolve2/open-math-agents/pull/227766)

## Research evidence

| Research requirement | Application here |
|---|---|
| Statement fidelity | Compare complex scalars, completeness, the unit, all algebraically maximal proper left ideals, finite generation with left coefficients and algebraic finite dimension. A topological generating set or a proof for a subclass changes the claim. |
| Adversarial reading | Test intermediate estimates and their quantifiers independently. A false intermediate sentence can coexist with a valid main theorem if a corrected proof supplies what is needed. |
| Formal verification | The public checker report from gwr0-0 describes the exact PR file compiling against the tracked statement. The project also compiled the statement and disproof from source with cached Mathlib prerequisites. These reports cover the principal Lean theorem. The local finite-phase Lean lemma has a separate, narrower scope. [Public replay](https://github.com/lefttosolve2/open-math-agents/pull/227766#issuecomment-7530004260) · [Local replay](replay.md) · [Local phase lemma](../lean/README.md) |
| Credit and novelty | Credit the disproof team, identify published predecessors of positive subclass results and label new derivations by scope. A date, hash or fresh implementation gives no priority guarantee. |
| Evidence level | Distinguish finite calculations, paper proofs, kernel replays, semantic review and independent peer review. The research playbook calls for a separate human sign-off on statement fidelity before a release. |
| Research transparency | Describe AI's role and the human review actually performed. A model is a tool. The new draft cannot assert an author's personal approval, conflict-of-interest declaration or a publication decision for them. |
| Publication | A release needs a frozen paper, code and provenance record. DOI, SWHID, public peer review, human approval and journal status each require separate evidence. |
| Empirics | The claims are mathematical. Significance tests, confidence intervals for effect size, random seeds for purported observations, ML evaluation and statistical preregistration do not establish these claims. |

## Checks performed

* The public v0.1.0 prerelease, published December 8, 2026 at 22:06:30 UTC, resolves to commit `adf7b6e818fb019e15e4b1148a9f7433ab6781fb`. The four downloaded attachments matched the release API digests. The archive matched all 62 Git blobs, and both separate PDFs matched fresh Tectonic rebuilds of the frozen sources. All 10 historical unit tests passed on the restored snapshot. Nine deliberate changes to disposable archive or download copies were detected. [Path index, digests and reproduction commands](review-index.md) · [Public research release](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/tag/v0.1.0)

* A fresh public checkout of `43b2699d4bb8b9d689151916c83edcd95e0a251b` reproduced the finite commands and the paper. With Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1796688000`, the rebuilt PDF's SHA-256 was `e77f887f1735c2f5aad777101155f94f9a4a461de08d8db51bc9965f472bf156`. The GitHub Actions API showed all three jobs successful for `2dc628dcd4408ca6f0739f6d39031c7a97fcd74a`. The earlier hosted run records the Ubuntu interpreter provisioning failure. [Clean restore and both runs](hardening.md)
* The maintainer enabled a public research correction route with the ten finding classes. The issue-form YAML passed schema validation and all ten GitHub label definitions were read back through the API. The security reporting endpoint returned `enabled: true`. Repository settings recorded passive secret scanning and vulnerability alerts enabled. Automated Dependabot security-update PRs and push-time secret blocking were disabled on this repository to match the owner's direct-to-main policy. [Public labels](https://github.com/0thernes/dales-zelazko-exterior-tower/labels) · [Reporting guide](../CONTRIBUTING.md)

* Compared SHA-256 values using PowerShell `Get-FileHash` on all named inputs and both sets of standards. The value for the manuscript identifies the private input used by the auditors.
* Fetched the author's public PDF attachment and independently hashed the 417,071 bytes. They match the supplied PDF exactly. [Author's public copy](https://github.com/user-attachments/files/36046512/dales-zelazko-disproof.pdf)
* Checked the two action identities in the workflow against their GitHub release commits. The workflow specifies read-only repository access, an exact Python version and three operating systems. Hosted execution requires a push to a configured remote. [Checkout v7.0.1](https://github.com/actions/checkout/commit/3d3c42e5aac5ba805825da76410c181273ba90b1) · [setup-python v7.1.0](https://github.com/actions/setup-python/commit/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0)
* Parsed the actual YAML and inspected the operating-system matrix. Checked `tools/agent_context.py` with Ruff 0.17.6, corrected its reported spacing issue and reran Ruff successfully.
* On Windows AMD64, CPython 3.12.10, reproduced the context in an empty temporary tree with brackets in its name and a working directory outside the tree. An absent output, an extra byte in the output and a change to the source each made `--check` exit 1. That mode preserved the modified output byte-for-byte. Regeneration restored exit 0 and reproduced SHA-256 `165ed5ab9fc3537ff222e5029dea0b8b75858ee98751f36855b40c394ef650f7` for the unmodified inputs. Replay the positive case with `python tools/agent_context.py --check`.
* Independently ran `py -3.12 tools/verify.py --rust --output <temporary-file>` with CPython 3.12.10 and rustc 1.94.1 on Windows AMD64. The output reproduced the archived [finite-model report](../evidence/finite-models.json) byte for byte, SHA-256 `39bf08cc548fede759c0163607b06411980177e7654f754cf8bcade8a3497d62`. Python and Rust agreed on all 8,190 binary word coordinates of lengths 1 through 12. These are finite-model cases. Ruff's E9, F63, F7 and F82 checks passed on the Python tools.
* On the same physical machine, Ubuntu under WSL2 (Linux 6.6.87.2, x86_64, Python 3.12.3) passed the context check and reproduced all fields of the Python-only report. Compared the parsed JSON to the Windows report with its Rust-only field removed. On Windows, built the Rust oracle with overflow checks enabled at both optimization levels 0 and 3. Both runs emitted 8,190 identical rows, SHA-256 `0836da241e8dd8d38a968544faed03093e773ad7a29c93049873b4be1cf6c361`. This tests the full fixed input domain against arithmetic overflow in the current code.
* Checked every diagonal value against word reversal and against simultaneous bit complementation. Both symmetries held for all 8,190 words. The Windows Python-only report also had identical SHA-256 `0f86705a7d95edf7c450a32107e98595c97f7b0117dea562c25d5ccbf7343181` under `PYTHONHASHSEED` values 0, 1, 2, 64 and 999983.
* Derived parity-specific all-degree formulas for this model and compared every archived maximum and every computed coordinate by running `python tools/singlet_check.py` on Windows and Ubuntu WSL2. Each run agreed on all 8,190 coordinates and 12 maxima. [Proof and historical context](../research/singlet-windows.md) · [Comparison program](../tools/singlet_check.py)
* Ran `py -3.12 -B tools/tensor_check.py` independently. It checked 5,460 complex coefficient pairs with ranks 2, 3, 5, 8, 13 and 21. These counts belong to a separate rotated-basis quotient.
* Validated the citation file against the official Citation File Format 1.2.0 JSON schema using Python jsonschema with format checks. At that historical check, its version 0.1.0 agreed with the changelog. Verified that all local file destinations in README, CLAIMS, NOTICE, AGENTS, llms.txt, the Cursor rule, the singlet note and this standards record exist. [Pinned CFF schema](https://github.com/citation-file-format/citation-file-format/blob/396f738fb025b1d8acdb02a56ffc923f95dc8999/schema.json)
* Reviewed the finite-codimension proof algebraically. For $J=\mathrm{Jac}(A)$ with $A/J$ finite-dimensional, choose the semisimple decomposition $A/J=\bigoplus_i A/M_i$ with multiplicities. The natural maps $A\to A/J$ and $A^r\to A/J$ give a pullback. Its projections onto both free modules split. Thus $J\oplus A^r\cong A\oplus\bigoplus_i M_i$; finitely generated $M_i$ imply finitely generated $J$. Under the hypothesis on all maximal left ideals, this implication appears already in Dales and Żelazko, Lemma 2.8, and their Lemma 2.9 covers arbitrary finite-codimensional two-sided ideals. [Original paper, p. 9 of the preprint](https://arxiv.org/pdf/1209.3530#page=9)
* Reviewed the analytic step independently. Open mapping gives pointwise coefficient lifts with a uniform sum-of-norms bound. Iterating that bound controls the norm of the quotient map by the finite-dimensional span of the short words. A nonzero quotient map onto a normed quotient has norm one. Hence a strict upper estimate below one forces that span to equal the whole algebra. This proof requires no bounded linear selection of lifts.
* Rebuilt six deliberate faults in separate temporary copies and executed the verifier after each change. The files under review had SHA-256 `452d28a427eff1c9f9d10c61f7f9f3210767ec7e1a2e695f4bc9149bc5b99e10` (Python) and `67c649233a6adc542544d5252fa0084a0b21465e9c4d9c280f964cef871f0478` (Rust). In each copy the process exited 1 and its diagnostic identified the faulty invariant. Restore the source bytes before introducing the next change.

| Isolated change | Rejection diagnostic |
|---|---|
| Make every packet permutation sign positive | `antisymmetry` |
| Require the two-stage expansion to have only positive coefficients | `two-level wedge` |
| Halve every diagonal contribution in the rational window projector | `projector trace` |
| Remove the failed-measurement transition to the next phase | `phase elimination` |
| Return the complementary projector diagonal from Rust | `Rust minor` |
| Shorten the Rust window loop to lengths 1 through 11 | `missing Rust coordinates` |

The last two changes were tested with `--rust`. The six selected faults assess those six checks. They do not define an overall mutation-coverage percentage.

## Repository items A01–A45

“Open” means the complete standard acceptance criterion has yet to be evidenced. “Outside scope” gives the condition that is absent from this working draft. A file or a workflow alone supplies only part of the evidence for items requiring actual execution.

| ID | Disposition and evidence |
|---|---|
| A01 | README explains the purpose and links the evidence, licence and replay instructions. The finite commands reproduced from the published clone at `43b2699`. The local link review covered the initial 20 file destinations. [Clean restore](hardening.md) |
| A02 | Public-repository recommendation. No badge has been verified for this audit. |
| A03 | The finite quickstart reproduced from a clean clone at `43b2699`. The same checkout also reproduced the PDF with the recorded timestamp. The original and additional Lean proofs use separately documented toolchains. [Clean restore](hardening.md) |
| A04 | The README now demonstrates two successful word-index calculations and a rejected nonbinary word. An end-to-end test mirrors the documented outputs and error status. The repository-wide concordance for all examples is still open. [Examples](../README.md#check-a-word-by-hand) · [Executable checks](../tests/test_word_index.py) |
| A05 | The README shows the degree-eight singlet window projections. The figure source documents the regeneration command and the PNG is 156,197 bytes. [Figure source](../tools/plot_singlet.py) |
| A06 | `LICENSE` contains Apache 2.0. `NOTICE.md` specifies CC BY 4.0 for research prose, Apache 2.0 for original software and separate attribution for outside works. Both codes are in `CITATION.cff`. |
| A07 | The changelog, release date and public v0.1.0 tag agree. The frozen v0.1.0 changelog lacks the standard's Unreleased section. The current tree has one. [Release index](review-index.md) |
| A08 | The v0.2.0 and v0.3.0 archives and their four standalone PDFs matched the corresponding public tags. The [0.3.0 receipt](release-0.3.0.md) covers all 133 tagged files. The v0.1.0 public tag, release title, archive prefix, changelog, CFF version and Lake package version agree. The historical tag points directly to the commit. The frozen tree has no root VERSION file or cross-file version test. [Release index](review-index.md) |
| A09 | The public-clone rerun reproduced the Rust-backed finite report, including 8,190 projector comparisons. The separate analytical oracle agreed on all 8,190 coordinates and 12 maxima. [Clean restore](hardening.md) |
| A10 | `main` was unprotected with zero required status checks. No repository rulesets were returned. The post-push run at `2dc628d` passed on all three hosts. [Hosted run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48171139796) |
| A11 | Verified for v0.1.0. GitHub published the research prerelease with notes consistent with its changelog, source ZIP, two PDFs and a SHA-256 manifest. All four uploaded assets were checked. [Download and verification](review-index.md) |
| A12 | The fresh-clone rerun reproduced the tracked outputs and left them unchanged. `.gitignore` covers the Python, TeX, Lean and native temporary files. [Clean restore](hardening.md) |
| A13 | `.gitattributes` and `.editorconfig` specify LF. `git ls-files --eol` showed no mixed index entries. Two working copies had CRLF, while both indexed blobs used LF. |
| A14 | `CONTRIBUTING.md` describes direct maintainer commits to main, informational CI and a public path for proposed corrections. Its three finite commands completed successfully. [Contributor guide](../CONTRIBUTING.md) |
| A15 | `CODE_OF_CONDUCT.md` identifies the maintainer for public moderation and links GitHub's private abuse reporting instructions. [Conduct](../CODE_OF_CONDUCT.md) |
| A16 | The repository API returned `enabled: true` for private vulnerability reporting. `SECURITY.md` identifies the supported draft and directs sensitive reports to its private channel. [Security reporting](../SECURITY.md) |
| A17 | `SUPPORT.md` routes mathematical questions, reproduction problems and sensitive disclosures. Its local files resolve. Hosted issue-form availability follows deployment to `main`. [Support](../SUPPORT.md) |
| A18 | The correction form contains a required single-choice dropdown with all ten finding classes. The YAML validated against SchemaStore's GitHub issue-form schema. No PR template is tracked. Hosted rendering of the new form follows its push to `main`. [Form source](../.github/ISSUE_TEMPLATE/research-correction.yml) |
| A19 | GitHub's repository API returned a matching description and five topics (banach-algebras, functional-analysis, joint-spectral-radius, lean4 and reproducible-research). |
| A20 | Open. The project has a docs directory. The full standard additionally asks for architecture and navigation checks. |
| A21 | Open for documenting any design decisions that materially affect the mathematical checks. |
| A22 | At the 0.1.0 release, official CFF schema validation passed for `CITATION.cff`. This review used jsonschema directly rather than the cffconvert wrapper. |
| A23 | The first two public commits on main attribute the work to 0thernes. GitHub maps commit `2dc628d` to the 0thernes account. [Revision](https://github.com/0thernes/dales-zelazko-exterior-tower/commit/2dc628dcd4408ca6f0739f6d39031c7a97fcd74a) |
| A24 | Open pending full-history and tracked-file inspection. A release PDF and generated agent context are intentional artifacts worth identifying explicitly. |
| A25 | At `2dc628d`, GitHub Actions returned success separately for Ubuntu 24.04, macOS and Windows. All three ran the Rust-backed golden-file comparison. The initial Ubuntu image failure and its correction are recorded. [Run evidence](hardening.md) |
| A26 | Open for a verified custom social preview. |
| A27 | Outside scope for this local paper and executable draft without a deployed site. |
| A28 | Outside scope for scripts run directly from a checkout. |
| A29 | Open for the ongoing research program if a release roadmap is maintained. |
| A30 | All ten finding classes were verified through the GitHub labels API, each with its definition. Existing labels unrelated to this taxonomy were retained. [Public labels](https://github.com/0thernes/dales-zelazko-exterior-tower/labels) |
| A31 | `Makefile` has working command definitions for finite verification and building the paper. The standard's separate setup, test and reproduce menu is open. |
| A32 | The canonical file is under 32 KiB, all its commands ran, and all three pointers and the llms.txt destinations resolve. The generated context matches both sources and rejected deliberate corruption. |
| A33 | Open pending verification that every configurable option and required input is documented. |
| A34 | Outside scope for batch scripts without a service or persistent job. |
| A35 | The public remote was cloned independently of the working directory and its finite artifacts reproduced. The project has no persistent application database. [Clean restore](hardening.md) |
| A36 | Outside scope because the draft deploys no running service. |
| A37 | Outside scope because the project makes no software performance claim. |
| A38 | Open for the language support statement. The draft uses English; interactive UI testing concerns any later interface. |
| A39 | The supplied standard is attributed above. Open for a complete release-time third-party inventory. |
| A40 | Outside scope. Running the verifier does not call an AI model. |
| A41 | Outside scope at the first draft, with no released interface being removed. |
| A42 | README declares experimental status, describes active correction intake and identifies the date of the research draft. [Status](../README.md#research-status) |
| A43 | A runnable example evaluates three binary words and checks the index of their squares. The normal verification target and hosted workflow invoke it. [Example](../examples/word_powers.py) |
| A44 | The reader guide explains the contested norm, principal generation and finite spectra and defines the terminology used by the paper. [Questions and terms](../docs/norms-and-generation.md) |
| A45 | Outside scope for a verifier without telemetry, user profiles or personal-data collection. Bibliographic attribution is the purpose of the public author names cited. |

## Verification items B01–B45

| ID | Disposition and evidence |
|---|---|
| B01 | At `43b2699` a fresh clone reproduced the finite report and rebuilt the six-page PDF with Tectonic 0.17.0 and the fixed timestamp, matching the archived SHA-256. [Reproduction record](hardening.md) |
| B02 | Open. Python, Rust and the CI actions are pinned. The hosted runner images can change. |
| B03 | Five Python hash seeds reproduced byte-identical Python-only output. Fixing `SOURCE_DATE_EPOCH=1796688000` also reproduced the original public paper PDF. [Clean restore](hardening.md) |
| B04 | The 0.1.0 revision of `CLAIMS.md` lists C01–C10 with evidence and challenges, and identifies the scope of the Lean checks. We resolved all 15 local file links in the reviewed ledger. The full paper proofs continue to require mathematical review. |
| B05 | Open pending per-claim mutation or falsification checks. A finite witness exercises a stated finite calculation only. |
| B06 | Missing, changed and corrupted context inputs were tested. Open for the other documented input boundaries. |
| B07 | Open for the per-fix mapping in a release changelog. |
| B08 | The archived finite report reproduced byte for byte locally. Each of the three hosted jobs at `2dc628d` also regenerated it and checked for an empty Git diff. [Three-platform run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48171139796) |
| B09 | Open if machine-readable evidence is distributed. Its parser and acceptance/rejection conditions need review. |
| B10 | Open pending property coverage per module. Case counts belong to the individual property and its input domain. |
| B11 | The rational orthogonalization and fraction-free determinant implementations agree exhaustively on all 8,190 specified window words. The audit uses exhaustive enumeration on this bounded domain. |
| B12 | The Python orthogonal-projection computation and separate Rust Gram-minor oracle cross-check the window calculation. Separate algebraic proofs cover the outside-domain claims. |
| B13 | The initial finite suite rejected six targeted mutations. The generator and matrix extension rejected seven additional isolated mutations. The hardening record specifies the changed expression and detecting test. [Mutation results](hardening.md) |
| B14 | Both invariances under word reversal and global bit complementation passed for every window word in the finite census. |
| B15 | Open for the application's file inputs under the build standard's fuzzing criterion. |
| B16 | Safe Rust was run under checked arithmetic in debug and optimized builds on the full fixed domain. ASan and UBSan were not run. |
| B17 | The task runner exposes `make lint`; the Linux workflow runs Ruff 0.17.6 on src, tests, tools and examples with informational status. The local command reported zero findings. |
| B18 | Open for strict checking of the project Python code. |
| B19 | Outside scope for single-process, sequential local verification logic. Running CI jobs on different machines does not share mutable state. |
| B20 | The replay compared exact rationals from two algorithms, tested lengths 1 and 12 and reproduced all shared fields under Windows and Linux. Two Rust optimization levels produced identical rows with overflow checks enabled. |
| B21 | The context generator's missing or stale output path was tested. Open for coverage of other external dependencies. |
| B22 | Upstream formal replay and new paper proofs have separate evidence levels. Open until every local formal claim has a checked statement and trust record. |
| B23 | Outside scope because the project defines no software coordination protocol. |
| B24 | Open for the connection between formalized critical components and the actual components being delivered. |
| B25 | Open for bounded model checking of the native Rust program. The Python/Rust value comparison verifies its bounded outputs only. |
| B26 | Outside scope because there is no speed or resource superiority claim. |
| B27 | Outside scope without a performance trend claim. |
| B28 | Outside scope for mathematical deductions and deterministic witnesses. |
| B29 | Outside scope without inferential comparisons on sampled data. |
| B30 | Outside scope without statistical effect-size claims. |
| B31 | Outside scope without a family of statistical hypothesis tests. |
| B32 | Outside scope for analytical derivations and exact finite checks. |
| B33 | Outside scope because no model is trained, selected or evaluated on a data split. |
| B34 | Outside scope because the delivered code does not call a generative model. |
| B35 | Open pending a dated project-level scan and finding disposition for a release. |
| B36 | Open for any verifier or replay that imports, compiles or interprets a downloaded proof. Pinning bytes and recording the trust boundary matter in that case. |
| B37 | Verified for v0.1.0. The manifest covers all three payloads. The checker pins the manifest's SHA-256 from GitHub, verifies each downloaded payload and compares the entire ZIP and standalone papers with the frozen Git tree. [Checksums and command](review-index.md) |
| B38 | Open for public v0.1.0. Running `gh attestation verify` on the downloaded tower PDF against this repository returned HTTP 404 for its SHA-256 digest. The two reproducible PDF builds have separate evidence. [Release review](review-index.md) |
| B39 | Verified the v0.1.0 archive contents against Git, regenerated both the finite-model JSON and rational-radius certificate, and compared their bytes. The historic release lacks a dedicated SHA-256 manifest naming every research input and result individually. [File-level review](review-index.md) |
| B40 | The public-clone and hosted finite checks are tied to commit IDs, commands and environments. For the additional formal work, the replay record identifies the upstream input bytes and compiler revisions. [Clean restore](hardening.md) · [Formal replay](replay.md) |
| B41 | README states the scope of the finite checks and the need for external review and priority research. The ledger distinguishes the formal disproof from paper proofs and finite witnesses. |
| B42 | Open for explicit falsifiers and inspection instructions for every headline result. |
| B43 | All three hosted machines independently executed the finite verification commands. A clean local clone additionally rebuilt the PDF. An outside operator's full reproduction of the added research remains open. [Reproduction record](hardening.md) |
| B44 | The report linked above supplies outside reproduction for the upstream target. The new lab needs its own outside reproduction. |
| B45 | Open. Internal adversarial review and an independent outside expert's review of the new manuscript carry different evidence. |

## Findings

| Class | Finding | Disposition |
|---|---|---|
| Conflict | One conversation note recommends signing commits. The later, authored build standard explicitly prohibits signing requirements. | The workflow uses read-only permissions and informational checks without a signing requirement. |
| Issue | The source note uses “disproof by contrapositive” for exhibiting a true hypothesis and a false conclusion. | This is the direct counterexample criterion for an implication. We identify the exact quantified statement and witness in the referee report. |
| Concern | A receipt can be taken as proving the working paper's entire prose or a global novelty claim. | Attach a scope and a source to each declaration, conditional proof, computation and priority statement. |
| Issue | The initial context-generator import block triggered Ruff I001. | Corrected in the working tree and retested. |
| Gap | This audit has no independent human review or reproduction of the new project. | Keep the local research draft's status explicit. |
| Gap | Three cycles of 1,000 full-repository hardening reviews require evidence for 3,000 separate comprehensive passes. | The [first](campaign/pass-0001.md) and [second](campaign/pass-0002.md) reviews cover 70 frozen paths. The [third](campaign/pass-0003-3e13632.md) covers 91. The [fourth](campaign/pass-0004-e305c1e.md) covers all 100 files of the affine endpoint revision. The [fifth](campaign/pass-0005-f770065.md) covers 113 files. The [sixth](campaign/pass-0006-a127e9d.md) covers all 133 release paths. The [seventh](campaign/pass-0007-b8b639f.md) covers 117 paths at a separately frozen commit. The [eighth](campaign/pass-0008-4d0588f.md) covers all 155 paths of the full spectrum and fourth-moment revision. The [ninth](campaign/pass-0009-4d0588f.md) separately covers the same 155 paths. The [tenth](campaign/pass-0010-c67d11b.md) covers all 177 paths of v0.4.0. The [eleventh](campaign/pass-0011-3fd4434.md) covers the 183-file merge with the PI, quiver and dynamical results. There are 2,989 reviews outstanding. Test cases and asset comparisons contribute evidence within each review. |
