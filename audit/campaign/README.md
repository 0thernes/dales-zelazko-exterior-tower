# Whole-tree review index

Ten reviews have file-by-file records. Reviews 0001–0002 and reviews 0008–0009 examined shared revisions in separate reviews. Reviews 0003 and 0005–0010 have multipart inventories. There are 2,990 whole-tree reviews outstanding in the requested three cycles of 1,000.

| Review | Reviewed commit | Tracked files | Reports | Principal findings |
|---|---|---:|---|---|
| 0001 | `b1a2ed203247eeac52206736c8c3850a9d7aabbb` | 70 | [Report](pass-0001.md) | Added the missing depth-zero tree coordinate, repaired serialization of very large integers and located the completed Lean object replay. |
| 0002 | `b1a2ed203247eeac52206736c8c3850a9d7aabbb` | 70 | [Report](pass-0002.md) | Distinguished dense range from surjectivity for substitutions, fixed zero-vector handling and protected generated outputs against interrupted writes. |
| 0003 | `3e13632d749e2851fa21f90a66f05d0e245e2037` | 91 | [Overview](pass-0003-3e13632.md) · [Mathematics](0003-mathematics.md) · [Software](0003-software.md) | Found an integer determinant incorrectly evaluated as zero and a trivial character incorrectly accepted. Checked where the cardinality theorem and algebraic classification apply. |
| 0004 | `e305c1eb47c35409ab28f032de506af0822cd5e7` | 100 | [Report](pass-0004-e305c1e.md) | Tested exact Lean theorem types and axioms, strengthened finite-dimensional lamplighter representations and reproduced four PDFs byte for byte. |
| 0005 | `f77006545e4511232f5b660dcaa5ba8a067ba3cb` | 113 | [Overview](pass-0005-f770065.md) · [Mathematics](0005-mathematics.md) · [Software](0005-software.md) · [Records](0005-records.md) | Reproduced the redirected Windows proof-log failure, opposite-frequency error, default Make regression and concurrent-output failures. Matched all four frozen PDFs. |
| 0006 | `a127e9dcb33da2061b8ca82fa8d07d52430a2c8c` | 133 | [Overview](pass-0006-a127e9d.md) · [Mathematics](0006-mathematics.md) · [Software](0006-software.md) · [Records](0006-records.md) | Detected a reflection-blind native check and incomplete campaign rows. Challenged dimension transfer and matrix cutoff coordinates against the released sources. |
| 0007 | `b8b639f11733c69652b8f3dddfa9c1461bfdd1bb` | 117 | [Overview](pass-0007-b8b639f.md) · [Mathematics](0007-mathematics.md) · [Software](0007-software.md) | Corrected an off-square probability formula, protected both figure outputs against interrupted writes, and located stale paper and storage references. |
| 0008 | `4d0588fefe3c45892a2bf93f752475b23e31bcf4` | 155 | [Overview](pass-0008-4d0588f.md) · [Mathematics](0008-mathematics.md) · [Software](0008-software.md) | Corrected the complex spectral density, negative rounding, certificate acceptance and Windows command status. Rebuilt seven PDFs and checked the archived releases. |
| 0009 | `4d0588fefe3c45892a2bf93f752475b23e31bcf4` | 155 | [Overview](pass-0009-4d0588f.md) · [Mathematics](0009-mathematics.md) · [Software](0009-software.md) · [Records](0009-records.md) | Found acceptance of contradictory audit revision declarations, checked the original exports and independent collision multiplicities, and independently reproduced the signed-rounding error. |
| 0010 | `c67d11b32bf306c3fcdfc4057eef5f49bebdcae5` | 177 | [Overview](pass-0010-c67d11b.md) · [Mathematics](0010-mathematics.md) · [Software](0010-software.md) · [Records](0010-records.md) | Fixed exact large path-count output, iterator path loss and invalid model and sampler inputs. Rebuilt ten papers, checked strict division and matrix embeddings, and reconciled historical proof and release bytes. |

## Check the inventories offline

Run `python -B tools/check_campaign.py` from the repository root, or run `make verify` for the full suite. Each numbered review must follow its predecessor, each listed report must contribute file dispositions, and their combined rows must cover each path at the recorded commit exactly once. The checker validates pinned file links and rejects copied sets of path/disposition pairs at the same commit, including sets with reordered rows or different report boundaries. It checks reports named `pass-NNNN.md`, `pass-NNNN-<hex>.md` or `NNNN-<lowercase-name>.md`. Other Markdown files can hold notes.

The checker compares the text of the dispositions. Assessing whether different wording records original review work, or whether a reported calculation is sound, requires reading the reports and examining their evidence. Running the checker repeats an inventory check.

Python 3.9 or later and Git are required. A shallow clone may lack a reviewed commit. To obtain the missing history from the configured remote, run `git fetch --unshallow origin` in a shallow clone, then rerun the checker. The check itself makes no network requests.
