# Should the service submit a second order?

**Local review · December 26, 2026** · [Source before this change](https://github.com/Piloxa/ilop/tree/8719008a196f17bfd6ae293e9230908dff6c3129)

117 of 117 offline cases passed. The development dependency audit returned zero findings after updating Ajv to 8.20.0.

## Run it yourself

From a clean Git checkout use Python 3.12. The short example needs no account or installation of packages.

```sh
python3 review/example.py
python3 review/check.py
```

A changed quote requires new review. A replay points back to an existing job. An uncertain outcome calls for reconciliation.

Reads [three saved responses](../examples/) separately. The [offline suite](../conformance/) also tests the reference adapter. Neither check contacts a live carrier.

## What the checks cover

[The checker](check.py) inspects tracked text for selected credential markers, checks the required review files and tests three synthetic rejection cases.  These checks cannot rule out every security issue. Package results apply only to the dependency lists audited on the review date.

The [workflow](../.github/workflows/evidence.yml) includes running the offline conformance suite. Look up the exact revision in [GitHub Actions](https://github.com/Piloxa/ilop/actions) to distinguish a hosted result from this local review.

## Repeat the package checks

Use Node 22 in a clean checkout.

```sh
npm audit --include=dev --audit-level=low
npm ci --ignore-scripts
npm test
```
