# Verification of the three quiver manuscripts

All calculations below used the Z workspace. The three manuscripts have written mathematical proofs. The finite programs exercise their constructions and test the stated boundaries. They use the Python standard library.

| Command from the repository root | Run and outcome |
|---|---|
| `python -B tools/check_quiver_growth.py` | Compared strongly connected components and growth certificates with exact rational generating functions and their poles on 85,303 labelled adjacency matrices. Included 11 named graph controls and 11 rejected malformed inputs. |
| `python -B tools/check_quiver_realization.py` | Fourteen basic multiplication tables yielded 10,848 nonzero binary products and 55,300 nonzero associative triples. The separate 180-dimensional model has quotient block sizes 2, 3 and 1. Its radical and radical square have dimensions 166 and 138. Primitive compression recovers six arrows. |
| `python -B tools/check_quiver_identities.py` | All 740 displayed basis substitutions in four small graphs vanished in the predicted degree. Each of forty triangular staircase substitutions admits exactly one nonzero ordering. Two free loops give a nonzero commutator. |
| `python -B tools/check_local_grading.py` | Compared shortest equal-length collisions by two algorithms on 19,767 quivers. Of these, 149 passed for ordinary length and 563 admitted the constructed integer grading. The separate bounded enumeration of 20,356 walks found no weighted ambiguity. |
| `python -B tools/check_local_grading.py --matrix "[[0,2],[0,0]]"` | Exhibits the two labelled parallel arrows that collide at length one, and assigns distinct positive weights. |

The second graph sweep overlaps the first. It tests a different assertion on those same inputs. None of these counts is a count of repository reviews.

## PDF builds

The three PDFs were each compiled twice from identical source in separate directories using cached Tectonic resources and `SOURCE_DATE_EPOCH=1796716800`. Each pair matched byte for byte. All 12 pages rendered and contained extractable text. The native Windows engine reported a Fontconfig configuration diagnostic and produced the following files.

| Manuscript | Pages | SHA-256 |
|---|---:|---|
| [Radical quiver classification](../paper/quiver-dichotomy.pdf) | 5 | `720fe46798d8a453ebeb6927000cdf0248d380f2f50d1e43e03ffb101cc0467f` |
| [Polynomial identities](../paper/infinite-quiver-identities.pdf) | 3 | `82ee005299a15f71b9c9067cdf53d2b19efdd27d6d5c43d7780e6e0f7460b9b7` |
| [Local gradings](../paper/locally-graded-quivers.pdf) | 4 | `ab1e00acce0c1f7c097586405e396869d42f82cd05e634d08aeb69224627639f` |

The independent Rust kernel replay in the [original audit](nanoda.md) concerns the submitted counterexample. Formalization of these three additional manuscripts and outside mathematical review are open.

## Addendum on coefficient rings

The [automaton monomial algebra manuscript](../paper/regular-monomial-embeddings.pdf) extends the finite-quiver representation to algebras whose surviving words form a regular language. It proves a class case of questions of Belov and Lorenz. Its variable-count conclusion uses the classical automaton representation and the rank construction above. Its matrix-size lower bound for the ordered-letter family uses the Amitsur–Levitzki identity and a specialization onto all upper triangular matrices.

Running `python -B tools/check_regular_monomials.py` tested 29,984 factorizations of words in five finite automata and distinguished 175 surviving word images at their initial states, counted separately by fixture. The checker also rejected a nonfactorial language and detected exponential growth of the free two-letter language. Direct integer matrix multiplication checked all 5,704 words of lengths zero through five for ordered alphabets of sizes one through five. Their 461 surviving monomials had distinct exponent vectors within each algebra. At specialization it recovered all 35 triangular matrix units across the five sizes.

Two cached builds in separate directories at `SOURCE_DATE_EPOCH=1796716800` produced the same four-page PDF, SHA-256 `88466c9c78ad510832f20e756f0c6d8216d3704e7ef781231e62657a838a2c1e`. All four pages rendered and contained extractable text. This addendum first appeared after v0.4.0. Its statements have written proofs, and their priority and outside mathematical review remain open.
