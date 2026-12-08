# Verification of the 0.2.0 research release

GitHub published the [research prerelease](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/tag/v0.2.0) on December 8, 2026 at 23:00:05 UTC. Its [tagged commit](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/aff8682f45fc19a8dd459100519ff2ff3b6c5de4) is `aff8682f45fc19a8dd459100519ff2ff3b6c5de4`. All four hosted jobs completed successfully, including the three Linux Lean module replays and the finite checks on Linux, macOS and Windows. [Hosted run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48181936881)

| Downloaded asset | SHA-256 |
|---|---|
| affine-endpoint.pdf | b80274c29f62aa3cce6f2ae546157e6247beb93079d2b0f719a847e75cf23a48 |
| dales-zelazko-exterior-tower-0.2.0.zip | 7d4f5b2cced3f9bcb357df0d97d95967fe381f4f48793913e4c3b83dec1b3136 |
| generator-changes.pdf | d803be2366977238eb4d30feb34639f9f1cc2dbcaa07013732ca5843d6df60ec |
| lamplighter.pdf | dd119e478f5b665a3e3005d61c1c8bb0a35551708bb1fab5d6c4d4e9597e2ef8 |
| SHA256SUMS.txt | c02ea3646f973de24583b89068c6a5ad72d0d7c79237f9aa9d6a8995dedcf5d0 |
| tower.pdf | cfc452f4407c0c72c8f4802cf59a576dd90bd8fde551520dc6d4aed16551efae |

The six downloads matched the GitHub asset digests. Archive verification compared all 109 files (1,500,265 uncompressed bytes) with their literal tagged Git blobs, checked the archive commit comment and 22 directory entries, and compared each standalone PDF with its matching blob. A fresh public clone rebuilt all four PDFs byte for byte with the Tectonic commands and source dates in the Makefile. All 27 pages have extractable text. The Windows CPython 3.12 run discovered 31 unit tests, including one platform-dependent skip.

From a Git checkout containing the tag, run the following commands. The SHA-256 supplied to the verifier identifies the independently retrieved checksum manifest.

~~~sh
gh release download v0.2.0 --repo 0thernes/dales-zelazko-exterior-tower --dir release-0.2.0
python -B tools/check_release.py release-0.2.0 --tag v0.2.0 --manifest-sha256 c02ea3646f973de24583b89068c6a5ad72d0d7c79237f9aa9d6a8995dedcf5d0
~~~

The [claim ledger](../CLAIMS.md) gives the proof status per result. The positive scalar-residue classification and the original disproof have different formal targets. The [independent Rust kernel verification](nanoda.md) concerns the submitted disproof. The public archive check is a release-integrity review. It adds no comprehensive pass to the three records in the [campaign](campaign/pass-0003-3e13632.md).
