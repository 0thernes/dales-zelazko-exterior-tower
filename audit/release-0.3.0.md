# Verification of the 0.3.0 research release

GitHub published the [research prerelease](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/tag/v0.3.0) on December 8, 2026 at 23:36:35 UTC. The public tag resolves to [a127e9dcb33da2061b8ca82fa8d07d52430a2c8c](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/a127e9dcb33da2061b8ca82fa8d07d52430a2c8c). A fresh download of all six attachments matched every server-reported SHA-256 digest and size. [Release metadata](https://api.github.com/repos/0thernes/dales-zelazko-exterior-tower/releases/474474860)

| Downloaded asset | Bytes | SHA-256 |
|---|---:|---|
| affine-endpoint.pdf | 126423 | e203ec5475d191dec15b529b1ce6ffdf997b0245890a6b896cbbdec85d3a939e |
| dales-zelazko-exterior-tower-0.3.0.zip | 1121495 | 2bbf428ec2e31213f97cc793ef2522228933961362fecbc9da1a70d91aad2cd5 |
| generator-changes.pdf | 108582 | d803be2366977238eb4d30feb34639f9f1cc2dbcaa07013732ca5843d6df60ec |
| lamplighter.pdf | 120262 | e2a9b2c12f44fa2eea03644fd2b38a0d9c401a0d01258e3a5aa981ad729582fc |
| SHA256SUMS.txt | 437 | 520b4b7ea3102f110be2b8d2e873da7ffa9fa715a75cc5c3707db55771fb28c2 |
| tower.pdf | 112587 | cfc452f4407c0c72c8f4802cf59a576dd90bd8fde551520dc6d4aed16551efae |

The ZIP matched 133 Git blobs containing 1,800,336 uncompressed bytes, 22 directory entries, and the tagged commit in the ZIP comment. Both the hosted copies of the four papers and their versioned SSD copies matched the tagged Git blobs. A clean public clone rebuilt all four PDFs into empty temporary output directories with the source dates recorded in the Makefile. All 34 pages contained extractable text. Across the four files, all 110 internal PDF link annotations resolved to a named destination on a valid page. The papers contain 40 external link annotations. Several repository links embedded in the PDFs point to the moving main branch. Use the tagged tree above for the source contemporaneous with these PDFs.

In that clone, CPython 3.12 discovered 47 tests on Windows, with one POSIX-only skip. Ruff passed and the Rust-backed census reproduced its committed JSON byte for byte. Linux, Windows and macOS passed the hosted finite checks. The separate Linux job compiled four Lean source modules and checked six literal theorem types and their exact transitive axiom reports. The checks on the normalized-span plateau reach a dimension bound. The generic division algebra and trace arguments in the dimension-transfer theorem have written proofs. [Hosted run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48187969437) · [Claim ledger](../CLAIMS.md)

Run the following from a checkout containing the tag. Obtain the manifest digest from an independent copy of the release metadata when reproducing the check.

~~~sh
gh release download v0.3.0 --repo 0thernes/dales-zelazko-exterior-tower --dir release-0.3.0
python -B tools/check_release.py release-0.3.0 --tag v0.3.0 --manifest-sha256 520b4b7ea3102f110be2b8d2e873da7ffa9fa715a75cc5c3707db55771fb28c2
~~~

The [indexed hardening campaign](campaign/README.md) records whole-tree reviews separately from release verification.
