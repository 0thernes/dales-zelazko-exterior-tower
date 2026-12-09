# Verification of the 0.4.0 research release

GitHub published the [research prerelease](https://github.com/0thernes/dales-zelazko-exterior-tower/releases/tag/v0.4.0) at 2026-12-09T00:25:47Z. The public tag resolves to [`c67d11b32bf306c3fcdfc4057eef5f49bebdcae5`](https://github.com/0thernes/dales-zelazko-exterior-tower/tree/c67d11b32bf306c3fcdfc4057eef5f49bebdcae5). A fresh download on Z matched the release's full set of twelve attached files. Each SHA-256 digest and byte count below matched the value reported by GitHub. [Release metadata](https://api.github.com/repos/0thernes/dales-zelazko-exterior-tower/releases/474510771)

| Downloaded asset | Bytes | SHA-256 |
|---|---:|---|
| affine-collisions.pdf | 104587 | `bd66a9e5caf226b2c4c939e3d65e7688ea39ef993512ec7d373f894f4fafc16b` |
| affine-endpoint.pdf | 126423 | `e203ec5475d191dec15b529b1ce6ffdf997b0245890a6b896cbbdec85d3a939e` |
| affine-log-moments.pdf | 122442 | `ce999e31310ac6dee893ae16acf42b348c0ec44339bc0706df5450ab3b10106d` |
| dales-zelazko-exterior-tower-0.4.0.zip | 1851228 | `7636df197ce585681a3ed0c0d11113442920ceee1a7ba6578f65d74fdeb79c15` |
| generator-changes.pdf | 108582 | `d803be2366977238eb4d30feb34639f9f1cc2dbcaa07013732ca5843d6df60ec` |
| infinite-quiver-identities.pdf | 61081 | `82ee005299a15f71b9c9067cdf53d2b19efdd27d6d5c43d7780e6e0f7460b9b7` |
| lamplighter.pdf | 120262 | `e2a9b2c12f44fa2eea03644fd2b38a0d9c401a0d01258e3a5aa981ad729582fc` |
| locally-graded-quivers.pdf | 71995 | `ab1e00acce0c1f7c097586405e396869d42f82cd05e634d08aeb69224627639f` |
| quiver-dichotomy.pdf | 82376 | `720fe46798d8a453ebeb6927000cdf0248d380f2f50d1e43e03ffb101cc0467f` |
| SHA256SUMS.txt | 975 | `7ccaaa6dbb7ecab1e29a488cbbe70e820f80aef3073833cac05a0349b3a3fcf4` |
| spin-spectrum.pdf | 103868 | `dc49ba5a0722a74f85b939c665e21b7a14a0d63ff9f1bc8f113ac9c0b8d8a536` |
| tower.pdf | 112587 | `cfc452f4407c0c72c8f4802cf59a576dd90bd8fde551520dc6d4aed16551efae` |

The archive matches all 177 files at the tag (2,848,999 bytes of Git blob content), 22 ZIP directory entries and the complete commit ID in the ZIP comment. The ten standalone PDFs match their respective tagged blobs. All 70 PDF pages contained extractable text, and the reading-library copies matched the downloaded PDFs. The three new manuscripts each rebuilt byte for byte. [Mathematical checks and paper builds](quiver-verification.md)

The branch and tag runs each passed five jobs. The campaign job checked the file inventories, the three platform jobs ran the finite checks, and the Lean job checked the existing four companion modules and their six public contracts. The quiver theorems have written proofs. [Branch run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48195823009) · [Tag run](https://github.com/0thernes/dales-zelazko-exterior-tower/actions/runs/48195899602)

To reproduce the content check, run the following from a checkout containing the tag. The digest in the command comes from the public metadata for the manifest.

~~~sh
gh release download v0.4.0 --repo 0thernes/dales-zelazko-exterior-tower --dir received-0.4.0
python -B tools/check_release.py received-0.4.0 --tag v0.4.0 --manifest-sha256 7ccaaa6dbb7ecab1e29a488cbbe70e820f80aef3073833cac05a0349b3a3fcf4
~~~

The [research claims](../CLAIMS.md) describe the scope of the results. The [hardening campaign](campaign/README.md) records the nine whole-tree reviews available at this tag.
