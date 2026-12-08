# Contributing a correction

Start with the claim identifier in the [claims ledger](CLAIMS.md), or cite an exact page, theorem, source line or command. Include the revision you inspected. For a logical error, give the first inference that fails and explain whether the conclusion survives. For a missing attribution, identify the earlier result by theorem number and stable source link. Submit the evidence through the [research correction form](https://github.com/0thernes/dales-zelazko-exterior-tower/issues/new?template=research-correction.yml).

For a computational discrepancy, record the operating system, Python and Rust versions, command, expected result and actual output. These commands exercise the finite witness calculations and the independent analytical oracle.

```sh
python tools/verify.py --rust
python tools/singlet_check.py
python tools/tensor_check.py
```

The repository maintainer applies accepted changes directly to `main` and credits the source of the correction. CI reports the results after each push. Readers can track the resulting revision through the issue and [change history](CHANGELOG.md). Use the [private security channel](SECURITY.md) for disclosures about repository software or automation.
