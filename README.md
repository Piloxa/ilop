# Intent Logistics Orders Protocol (ILOP)

**Draft 0.2** · An AI assistant prepares a real-world order. A person reviews its contents, destination and total. How should a service handle a changed price or an uncertain delivery?

[Try the address-change exercise](REVIEW-EXAMPLE.md) · [Read the draft](SPEC.md) · [Trace each rule to its tests](docs/conformance-matrix.md)

## Should the service submit a second order?

`python3 review/example.py`

A changed quote requires new review. A replay points back to an existing job. An uncertain outcome calls for reconciliation.

[Reproduce the checks](review/RESULTS.md) · [GitHub runs](https://github.com/Piloxa/ilop/actions)

## One order, three independent questions

| Question | Evidence to inspect |
| --- | --- |
| What did the person approve? | Exact document, address, service and total at review time. |
| Was the person charged? | Payment status, reported separately from the job. |
| Did the job happen? | Provider and carrier events, each with its own source. |

If an order times out, look up the original order before deciding what happened. When its outcome is uncertain, pause and reconcile the record. A blind retry could duplicate a charge or mailing.

## Evaluate an implementation

Start with the [provider guide](docs/provider-quickstart.md). The [offline checks](conformance/) document 117 cases. See the [Piloxa mapping](docs/piloxa-reference-mapping.md) for the distinction between the draft and one implementation.

The [Model Context Protocol](https://modelcontextprotocol.io) connects an assistant to a tool. ILOP describes the order and its evidence.

## Reference material

- **Spec:** [SPEC.md](SPEC.md) (draft v0.2) · [CHANGELOG.md](CHANGELOG.md) · [MIGRATION-v0.1-to-v0.2.md](MIGRATION-v0.1-to-v0.2.md)
- **Schemas:** [schema/](schema/) (JSON Schema 2020-12)
- **Examples:** [examples/](examples/), captured from the reference implementation and redacted
- **Conformance harness:** [conformance/](conformance/) (`npm ci && npm test`, 117 offline cases)
- **Vendor-neutral adapter:** [reference-adapter/courier-adapter.mjs](reference-adapter/courier-adapter.mjs)
- **Docs:** [provider quickstart](docs/provider-quickstart.md) · [MCP compatibility](docs/mcp-compatibility.md) · [privacy and proof](docs/privacy-and-proof.md) · [threat model](docs/security-threat-model.md) · [conformance matrix](docs/conformance-matrix.md) · [decisions](docs/architecture-decisions/)
- **Reference implementation:** [Piloxa](https://piloxa.com), USPS Certified Mail · [what is live there](docs/piloxa-reference-mapping.md)
- **Website:** [ilop.ai](https://ilop.ai)

## The promises every ILOP provider makes

1. Nothing is done or charged without the person's own approval of the exact document, destination, service and total, on a page or credential the agent cannot fake.
2. A changed price, document or destination cancels that approval.
3. Retrying never charges twice or creates a second job. If the outcome is unknown, the provider says so and reconciles instead of retrying.
4. Nobody says "sent" before the partner accepted the job, or "mailed" before the carrier has it.
5. Every answer says separately whether money was taken and whether the work happened.
6. Every proof says who vouches for it. Missing evidence is reported as missing.
7. Status is never unlocked by an order number alone.

## Scope

ILOP does not define payments, identity or a registry. It works with a provider-hosted approval page (the baseline) or, optionally, a host-issued agent-payment credential.

## Licence

Specification text: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Schemas, examples and code: [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). See [LICENSE.md](LICENSE.md).
