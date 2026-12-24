# A revised order and an uncertain result

[Project overview](README.md) · Fictional review exercise

A fictional person approves the original address. Change the address before placing the order. A change to a bound detail requires a new decision. The first file below illustrates the same rule with a changed quote.

| Observation | Expected interpretation | Mistake to catch |
| --- | --- | --- |
| [Changed quote](examples/authorize-binding-changed.json) | The order failed. Neither payment nor execution occurred. | Trying the revised amount under the old approval. |
| [Repeated request](examples/authorize-replayed.json) | Inspect the existing accepted job. Payment is recorded, execution is still false. | Starting another job or claiming USPS accepted the item. |
| [Uncertain outcome](examples/outcome-uncertain.json) | Execution is unknown. Reconcile the original order before any further action. | Changing unknown to failure and paying again. |

## Review notes

Record the payment and fulfillment fields separately, including null values. Compare with the [rule checklist](docs/conformance-matrix.md). Each file represents a separate scenario.

When reporting a difference, include the step, expected result and observed result. Use invented information only.
