<div align="center">
  <h1>Awesome PACT</h1>
  <p><a href="https://github.com/Balanov/awesome-pact/actions/workflows/ci.yml"><img src="https://github.com/Balanov/awesome-pact/actions/workflows/ci.yml/badge.svg" alt="CI"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-CC0--1.0-green.svg" alt="CC0-1.0 license"></a> <a href="https://github.com/Balanov/awesome-pact"><img src="https://img.shields.io/github/stars/Balanov/awesome-pact?style=flat-square&label=stars" alt="Stars"></a></p>
  <p><strong>Implementations, merchants, adapters and writing about verifiable agent payments.</strong></p>
  <p>
    <a href="https://awesome.re/badge-flat.svg">awesome</a> ·
    <a href="https://github.com/Balanov/pact">the format</a> ·
    <a href="https://github.com/Balanov/pact/blob/main/SPEC.md">spec</a>
  </p>
</div>

<a href="https://raw.githubusercontent.com/Balanov/awesome-pact/main/docs/readme/field-note.svg?inline=1"><img width="100%" src="https://raw.githubusercontent.com/Balanov/awesome-pact/main/docs/readme/field-note.svg?inline=1" alt="An offline PACT example from a EUR 146 offer to the matching receipt."></a>

<details>
<summary><strong>Follow the four steps and open the reference tools</strong></summary>

1. [Read the format](https://github.com/Balanov/pact/blob/main/SPEC.md).
2. [Create a reference trail](https://github.com/Balanov/pact-store).
3. [Check it offline](https://github.com/Balanov/attest) or [verify it in CI](https://github.com/Balanov/pact-conformance).

</details>

**The problem.** There is no single place where the implementations, merchants and tooling for verifiable agent payments are listed.

**What you get.**

- One line per project, alphabetically, in the section that fits.
- The format itself is open - the spec, the vectors and the schema are public.
- Implementations get a conformance badge, so the claim is checkable.
- Every listed project must be public and must actually use PACT.
- One pull request to add yours.
- CC0-1.0: the list itself is public domain.


PACT is a small format for agent-initiated payments: **quote, consent, commit, receipt**, every step
hashed and chained to the one before it, so anybody can replay the trail offline afterwards without
trusting the agent, the merchant or the machine in between.

The point of a format is that it is not owned by one implementation. This list collects the
implementations, the merchants, the adapters and the writing - and it exists to be added to.

PACT here means Protocol for Agent-initiated Commerce Transactions - the format in [github.com/Balanov/pact](https://github.com/Balanov/pact), not the unrelated PACT by openpactprotocol.

## Contents

- [The format](#the-format)
- [Implementations](#implementations)
- [Conformance and verification](#conformance-and-verification)
- [Merchants and adapters](#merchants-and-adapters)
- [Writing and talks](#writing-and-talks)
- [Related formats](#related-formats)
- [Contributing](#contributing)

## The format

- [pact](https://github.com/Balanov/pact) - the specification, the reference CLI, the JSON Schema and
  the conformance vectors. Also a GitHub template: fork it for your domain and keep the vectors.
- [SKILL.md](https://github.com/Balanov/pact/blob/main/SKILL.md) - the agent-facing summary, for tools
  that read the format.
- [SPEC.md](https://github.com/Balanov/pact/blob/main/SPEC.md) - the wire format: canonical JSON,
  SHA-256 digests, four steps, eighteen rejection codes.

## Implementations

<!-- Add yours here, alphabetically, one line: - [name](url) - what it does. -->

- [agent-payments-pact](https://github.com/Balanov/agent-payments-pact) - the format as a template
  instance for the agent-payments niche: the spec, the reference CLI and the canonical vectors.
- [attest](https://github.com/Balanov/attest) - independent Go verifier. One static binary, standard
  library only, offline, fail-closed. Runs the reference vectors unmodified.
- [pact-store](https://github.com/Balanov/pact-store) - a reference merchant with a browser demo you
  can run locally in thirty seconds.
- [pact.mjs](https://github.com/Balanov/pact/blob/main/pact.mjs) - the reference implementation of the
  format, Node.js 20+, zero runtime dependencies.

## Conformance and verification

- [pact-conformance](https://github.com/Balanov/pact-conformance) - a GitHub Action that verifies a
  payment trail in CI and fails the build on any rejection. Ships a badge.
- [vectors](https://github.com/Balanov/pact/tree/main/vectors) - the conformance vectors themselves: one
  valid trail and four that must be rejected. If your implementation disagrees with them, one of the
  two is wrong.

## Merchants and adapters

<!-- Add yours here: a merchant, a payment provider, a storefront, or an adapter to one. -->

- [merchant-pact](https://github.com/Balanov/merchant-pact) - the shop side of the format: the
  endpoint contract a shop implements, a reference shop in one file, and a runner that drives a
  shop over HTTP and verifies the trail it hands back.

## Writing and talks

<!-- Add yours here: articles, posts, videos, talks. -->

## Related formats

- [A2A](https://github.com/a2aproject/A2A) - how agents talk to agents.
- [AP2](https://github.com/ap2-protocol) - agent payment protocols, the neighbouring problem.
- [MCP](https://github.com/modelcontextprotocol) - how agents talk to tools.

## Contributing

Add one line, alphabetically, in the section that fits:

```markdown
- [name](https://github.com/owner/repo) - what it does, in one sentence.
```

Requirements: the project must be public, it must implement or use PACT, and it must have a link
that works. A conformance badge or a passing run of the vectors is the strongest possible claim -
please mention it.

If you built an implementation, open a pull request. If you disagree with a rule, open an issue on
the format repository instead: a divergence is worth more than a line in a list.

## Related projects

- [agent-roi](https://github.com/Balanov/agent-roi) - an open ROI calculator for agentic automation.
- [latch](https://github.com/Balanov/latch) - one tiny HTTPS contract between any agent and any service.
- [mcp-attest](https://github.com/Balanov/mcp-attest) - an authorization conformance harness for MCP servers.
- [readiness-probe](https://github.com/Balanov/readiness-probe) - measures what an AI shopping agent can actually read from a storefront.

## License

This list is [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). The projects it lists
keep their own licences.
