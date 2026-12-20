# AI Source Verification

AI Source Verification is a public seed repository for source verification for AI-mediated work.

## Purpose

Source, citation, provenance, and claim-verification patterns for AI-mediated work.

## What Source Verification Means

Source verification is the practice of keeping claims connected to the materials that support them. In this repository, that means documenting how a statement, citation, artifact, or AI-mediated output can carry enough provenance for a reviewer to inspect where it came from and what evidence it depends on.

This repository focuses on reviewable packets and examples. It does not assert that a packet proves truth by itself; it helps readers separate cited evidence, declared claims, and verification status.

## Relationship to C2PA and Content Authenticity

C2PA and content authenticity systems help preserve provenance for media and signed assets. This repository is adjacent to that ecosystem: it explores lightweight schemas and examples for AI-mediated source, citation, and claim review.

The current v0.1 materials should be read as exploratory packet patterns, not as a replacement for C2PA manifests, cryptographic signing, or formal trust infrastructure.

## Status

Early public seed repository. Candidate namespace only.

## v0.1 Packet Map

- Schema: [schemas/ai-source-verification-v0.1.json](./schemas/ai-source-verification-v0.1.json)
- Example packet: [examples/verification-packet-v0.1.example.json](./examples/verification-packet-v0.1.example.json)
- Boundary notes: [docs/policy/v0.1-boundary.md](docs/policy/v0.1-boundary.md)
- Contribution process: [CONTRIBUTING.md](./CONTRIBUTING.md)

## Check the v0.1 packets

Run these commands from the repository root with Python 3.12.

```sh
python3.12 -m venv .venv
.venv/bin/python -m pip install --require-hashes --only-binary=:all: -r tests/requirements.txt
.venv/bin/python -I tests/test_packets.py -v
```

The tests check the Draft 2020-12 schema and every JSON file under
`examples/`, `fixtures/valid/` and `fixtures/invalid/`. An invalid fixture must
parse as JSON and fail schema validation. The original invalid fixture
must fail specifically because it lacks `verificationContract`.

After dependency installation, the tests use local files only. A pass
establishes packet structure. Reviewers still need to check the claims,
source history and [receipt](receipts/ai-source-verification-v0.1-packet-receipt.md)
before signing off.

## Goals

- Define the domain clearly.
- Collect prior art and adjacent ecosystem references.
- Provide reusable schemas, examples, and templates.
- Support human review and agent execution.
- Preserve provenance, auditability, and governance boundaries.

## Non-goals

- This repo is not a universal standard.
- This repo does not claim ownership of the broader field or terminology.
- This repo does not canonize HUMMBL/BaseN/Ownward concepts unless explicitly marked and audited.
- This repo must not include private, internal, or secret operational content.

## Boundary

All content is exploratory unless later adopted through a reviewed governance path.

## Change Receipt

This README now clarifies source verification for first-time visitors, explains the repository's relationship to C2PA/content authenticity, and links the v0.1 schema, example packet, boundary notes, and contribution guidance.


## HUMMBL Ecosystem

This repo is part of the [HUMMBL](https://github.com/hummbl-io) AI governance architecture.

| Repo | Purpose |
|------|---------|
| [hummbl-governance](https://github.com/hummbl-io/hummbl-governance) (internal repo — fleet members only) | Governance runtime — kill switch, circuit breaker, cost governor, 34 primitives |
| [mcp-server](https://github.com/hummbl-io/mcp-server) (internal repo — fleet members only) | MCP server for Base120 mental models — 120 reasoning operators for Claude/Cursor |
| [base120](https://github.com/hummbl-io/base120) (internal repo — fleet members only) | 120 mental models for structured reasoning — stdlib-only Python library |
| [crab](https://github.com/hummbl-io/crab) (internal repo — fleet members only) | CRAB protocol — Check, Reason, Act, Bus for multi-agent turn execution |
| [docs](https://github.com/hummbl-io/docs) (internal repo — fleet members only) | Canonical public documentation — Mintlify-powered |
| [hummbl-toolkit](https://github.com/hummbl-io/hummbl-toolkit) (internal repo — fleet members only) | HUMMBL utility toolkit |

Learn more at [hummbl.io](https://www.hummbl.io).

---

## Author

**Reuben Bowlby** — Founder, [HUMMBL](https://github.com/hummbl-io)

- GitHub: [@hummbl-io](https://github.com/hummbl-io)
- X/Twitter: [@ReubenBowlby](https://x.com/ReubenBowlby)
- LinkedIn: [reuben-bowlby](https://www.linkedin.com/in/reuben-bowlby/)
- Website: [hummbl.io](https://www.hummbl.io)

## License

Apache-2.0. See [LICENSE](LICENSE).
