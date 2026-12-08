# Whole-tree review index

Five reviews have file-by-file records. Reviews 0001 and 0002 examined the same commit with different questions. Review 0003 divides its inventory across three reports. The requested three cycles of 1,000 reviews leave 2,995 reviews outstanding at this checkpoint.

| Review | Reviewed commit | Tracked files | Reports | Principal findings |
|---|---|---:|---|---|
| 0001 | `b1a2ed203247eeac52206736c8c3850a9d7aabbb` | 70 | [Report](pass-0001.md) | Added the missing depth-zero tree coordinate, repaired serialization of very large integers and located the completed Lean object replay. |
| 0002 | `b1a2ed203247eeac52206736c8c3850a9d7aabbb` | 70 | [Report](pass-0002.md) | Distinguished dense range from surjectivity for substitutions, fixed zero-vector handling and protected generated outputs against interrupted writes. |
| 0003 | `3e13632d749e2851fa21f90a66f05d0e245e2037` | 91 | [Overview](pass-0003-3e13632.md) · [Mathematics](0003-mathematics.md) · [Software](0003-software.md) | Found an integer determinant incorrectly evaluated as zero and a trivial character incorrectly accepted. Checked where the cardinality theorem and algebraic classification apply. |
| 0004 | `e305c1eb47c35409ab28f032de506af0822cd5e7` | 100 | [Report](pass-0004-e305c1e.md) | Tested exact Lean theorem types and axioms, strengthened finite-dimensional lamplighter representations and reproduced four PDFs byte for byte. |
| 0005 | `f77006545e4511232f5b660dcaa5ba8a067ba3cb` | 113 | [Overview](pass-0005-f770065.md) · [Mathematics](0005-mathematics.md) · [Software](0005-software.md) · [Records](0005-records.md) | Reproduced the redirected Windows proof-log failure, opposite-frequency error, default Make regression and concurrent-output failures. Matched all four frozen PDFs. |

## Check the inventories offline

Run `python -B tools/check_campaign.py` from the repository root. The checker compares each report's file rows with the complete tree of its recorded Git commit. It also checks the revision and destination of each linked file and combines the three parts of review 0003 before comparing paths. Repeating this command verifies the existing inventories. The reports supply the reasoning for their findings.

Python 3.9 or later and Git are required. A shallow clone may lack a reviewed commit. To obtain the missing history from the configured remote, run `git fetch --unshallow origin` in a shallow clone, then rerun the checker. The check itself makes no network requests.
