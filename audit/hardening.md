# Hardening record for the public research draft

## Mathematical review

The [referee report](referee.md) tracks all eight pages of the input and the additional claims outside the final Lean declaration. We checked the ring, scalar field, side of multiplication, quantification over maximal ideals, notion of finite generation, conclusion, source hashes and axiom set. The page 2 surjectivity argument fails for the Hilbert completion. The repaired trace argument and the explicit radius formula both preserve positive joint spectral radius. The finite-generation reduction on finite-codimension ideals is credited to Dales and Żelazko, Lemmas 2.8–2.9. [2012 paper](https://arxiv.org/pdf/1209.3530#page=9)

For the new paper we tested whether a phase argument could silently assume orthogonality. In general the projection onto a span can exceed the projection onto each individual phase. The proof expands one tensor factor at a time and removes a term only after it is orthogonal to every phase. We checked the cases $p=1,2,\infty$, arbitrary changes of admissible degree weight, the order of the limits in block size and tower stage, and the survival of entire aligned blocks. The explicit $2^{-522}$ bound requires the numerical choice rule printed in the PDF. The [claim ledger](../CLAIMS.md) specifies one way to challenge each main claim.

## Executable review

| Test | Domain and observed outcome |
|---|---|
| Exterior contraction | 1,841 packet words across six spaces. A two-level expansion produced 630 basis vectors with 20,160 disjoint signed word coordinates. |
| Overlapping windows | All 8,190 binary words of lengths 1–12. Python rational orthogonalization and Rust fraction-free minors agreed. A separate all-degree formula reproduced each finite value. |
| Nonorthogonal phase bound | 3,066 word-and-phase cases. The inequality held in each case and was strict in 3,058. |
| Complex tensor coefficients | 5,460 exact Gaussian-integer coefficient pairs. Non-real entries test conjugation conventions. |
| Negative controls | Six deliberate changes to the algorithms produced six rejections, including an incorrect sign and a missing degree. [Details](standards.md) |
| Source-level Lean | The 8,185-line submitted proof and a literal guard compiled with pinned dependencies. The additional phase recurrence compiled with warnings treated as errors. The geometric argument, norm formula and growth results have written proofs. [Disproof](replay.md) · [Phase estimate](../lean/README.md) |

## Package and restore review

We cloned the public repository at commit `43b2699d4bb8b9d689151916c83edcd95e0a251b` into a fresh directory. The Rust-backed report, analytical singlet oracle, complex tensor check and generated agent context all reproduced. Rebuilding the six-page PDF with Tectonic 0.17.0 and `SOURCE_DATE_EPOCH=1796688000` reproduced its exact SHA-256, `e77f887f1735c2f5aad777101155f94f9a4a461de08d8db51bc9965f472bf156`. Git reported no change to the tracked artifacts after this restore. [Restored commit](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/43b2699d4bb8b9d689151916c83edcd95e0a251b)

The initial Ubuntu 26.04 hosted image lacked Python 3.12.10. Pinning Ubuntu 24.04 allowed the same explicit interpreter version to run on all three hosts. The Linux, macOS and Windows jobs then passed, including the Rust-backed comparison with the committed JSON. [Initial run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48170920816) · [Three successful jobs](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48171139796)

The degree-eight figure was regenerated from three exact projections. Its PNG hash is 488ad1628e3798ebeceb278f81349d8a408127415f62c94bb8a4a5588684ef20. A final local check resolved 102 authored Markdown file or section references. Python source passed Ruff with the supported Python 3.9 target, Rust compiled with warnings denied and checked overflow, and the replay shell script passed a Bash syntax check.

The source paper was rebuilt with embedded title metadata and active internal references. Every PDF page contains extractable text. Document links and the two mathematical bibliographies were checked against the source or publisher. The research and build checklists have 90 individually identified dispositions. [Checklists](standards.md)

These records count actual reviews and reproducible test cases. The requested 3,000 comprehensive repository-wide review passes remain unperformed. External mathematical peer review and priority for the additional results remain open. The tools recommended in the input were evaluated against this workload. Rust provides a second exact implementation and Lean checks the proof terms. Random sampling and quantum execution would not discharge the universal proof obligations.

## Integration with concurrent research

Commit 199259a added a second paper on generator substitutions along with exact word-index, dimer and radius-certificate tests. Its authorship and claim scope are recorded in the [generator and operator ledger](../research/generator-index.md). We retained that work on main, ran all ten additional tests, and independently rebuilt the second PDF from the public checkout using its own source-date epoch 1796716800. The SHA-256 matched the committed PDF, 3d06c3399ab8e89ba0807a32f04a2b7bd0ba21ae9777340fdb5124001ac7d126. The combined finite suites passed on all three hosted operating systems. [Integrated CI run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48172297615)
