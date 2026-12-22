<p align="center">
  <a href="https://aisquare.studio/?utm_source=github&utm_medium=org_profile&utm_content=trace_hero">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="/profile/assets/aisquare-trace-dark.svg">
      <source media="(prefers-color-scheme: light)" srcset="/profile/assets/aisquare-trace-light.svg">
      <img src="/profile/assets/aisquare-trace-light.svg" width="100%" alt="One illustrative agent decision, step by step. Reasoning: a refund agent draws on the refund policy, the order record and a past decision, and its RML record shows one claim backed and one that contradicts the policy. Enforcement: a rule corrects its refund call to ask a person first. Learning: a person approves the new learning for every refund agent. Trust: the run leaves signed evidence that verifies offline, and the agent's trust and risk score updates.">
    </picture>
  </a>
</p>

<h3 align="center">AISquare is the real-time reasoning and learning platform for AI that never stands still.</h3>

<p align="center">
  Agents that explain every step and learn from every correction. Trust is the outcome.
</p>

<p align="center">
  <a href="https://aisquare.studio/?utm_source=github&utm_medium=org_profile">Website</a> ·
  <a href="https://docs.aisquare.studio/?utm_source=github&utm_medium=org_profile">Docs</a> ·
  <a href="https://trust.aisquare.studio/?utm_source=github&utm_medium=org_profile">Trust center</a> ·
  <a href="https://aisquare.studio/blogs?utm_source=github&utm_medium=org_profile">Blog</a> ·
  <a href="https://discord.com/invite/8tJ3aCDYur">Discord</a> ·
  <a href="https://x.com/aisquarestudio">X</a> ·
  <a href="https://www.linkedin.com/company/aisquarestudios">LinkedIn</a> ·
  <a href="https://www.youtube.com/@aisquare-studios">YouTube</a>
</p>

---

## What we build

Applications built on large language models inherit new abilities and new risks with every model release. Safety and trust cannot stay fixed while the models move. AISquare gives agentic AI a framework of reasoning and learning that keeps pace in real time.

| | What AISquare does | In the animation |
|---|---|---|
| **Reasoning** | Explainable AI agent reasoning. Context engineering combines your rules and records with the agent's own traces and code. Reasoning Markup Language (RML) records what the agent claimed, assumed and relied on. Fixed code, not the agent's own account, marks each claim backed, no source, contradicts or not checked, so hallucination detection rests on evidence. | Policy, the order and a past decision ground the agent. One claim is backed, one contradicts the policy. |
| **Agentic alignment and policy enforcement** | Runtime policy enforcement and AI agent guardrails. Each guarded reply or tool call is checked before it takes effect: allow, block, correct or warn. | A rule corrects the refund call to ask a person first. |
| **Learning** | Agent learning with a human in the loop. A failure or correction becomes a proposed learning. A person approves it, and every agent with the same job gets it on its next run. | A person approves the new learning for every refund agent. |
| **Trust** | Agent trust built on evidence. Each run leaves signed evidence, an AI audit trail an auditor can verify offline. Each agent earns a trust and risk score from its own reasoning, learning and results, with drift detection against each step's own map of normal. | The run is signed and the agent's trust and risk score updates. |

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://aisquare.studio/product/reasoning-graph?utm_source=github&utm_medium=org_profile"><img src="/profile/assets/platform-reasoning.webp" width="100%" alt="AISquare reasoning trace: each claim in an agent's reply is checked against its sources and marked backed, unbacked, hallucination or wrong output. Sample data."></a>
      <br><sub><b>Reasoning.</b> Each claim in a reply checked against its sources.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://aisquare.studio/product/policy-gates?utm_source=github&utm_medium=org_profile"><img src="/profile/assets/platform-enforcement.webp" width="100%" alt="AISquare policy enforcement: rule books run on an agent action, with the reply before and after enforcement and the rules violated, blocked and corrected. Sample data."></a>
      <br><sub><b>Enforcement.</b> Rules run on an agent action, with the reply before and after.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://aisquare.studio/product/learning-layer?utm_source=github&utm_medium=org_profile"><img src="/profile/assets/platform-learning.webp" width="100%" alt="AISquare learnings: a proposal to raise a refund approval limit, with its evidence, confidence and where it applies, waiting for a person to review. Sample data."></a>
      <br><sub><b>Learning.</b> A proposed learning with its evidence, waiting for a person.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://aisquare.studio/product/audit?utm_source=github&utm_medium=org_profile"><img src="/profile/assets/platform-trust.webp" width="100%" alt="AISquare trust: an agent's trust level, health by version, a signed run attestation and its AI Bill of Materials. Sample data."></a>
      <br><sub><b>Trust.</b> Trust level, a signed run attestation and the AI Bill of Materials.</sub>
    </td>
  </tr>
</table>

<p align="center"><sub>Product screens from <a href="https://aisquare.studio/?utm_source=github&utm_medium=org_profile">aisquare.studio</a>, with sample data.</sub></p>

Signed records carry an AI Bill of Materials (AI BOM). For AI compliance and AI risk management, they map to the frameworks auditors ask about, such as the EU AI Act and NIST AI RMF. See [Audit and AI BOM](https://aisquare.studio/product/audit?utm_source=github&utm_medium=org_profile).

AISquare connects to your agents through SDKs, a network proxy and OpenTelemetry. It supports closed model APIs and open models, and does not need access to model weights.

```sh
pip install "aisquare[explainability]"
```

Then follow the [quickstart](https://docs.aisquare.studio/docs/getting-started/quickstart?utm_source=github&utm_medium=org_profile).

## AISquare Research Lab

Each part of the platform comes out of the lab and continues in research. These are research directions, not shipped features:

- **In research: the uRML hub.** One RML record becomes shared reasoning. Each deployment will connect to a universal RML (uRML) hub as a spoke, and a person approves what it adopts.
- **In research: predictive enforcement from the hub.** The hub will help the gate prepare more verdicts before the step arrives. An early verdict will still need an exact byte match.
- **In research: more learning signals.** Signals from inside the model and from other spokes will join the learning engine, with new forms of learning. A person still approves each one.
- **In research: one score, one map.** One trust and risk score and one map for each agent, aligned to the ratings of the [Trust and Safety Institute](https://aisquare.studio/tsi?utm_source=github&utm_medium=org_profile).

Lab results, each true only for its stated setup:

| Result | Setup |
|---|---|
| **20 ms** median with predictive enforcement | Our voice lab, 53 active rules on one shared machine; early verdicts required an exact byte match |
| **49 ms** median added latency, **115 ms** at p90 | The same voice lab, 53 active rules |
| **4 of 4** scripted swarms detected within a minute | Whole-trace analysis in the test bed, after the run |
| **204 of 204** sessions with no access leak between workspaces | Two independent test methods, on the tested isolation paths |
| **54%** fewer tokens with a uRML briefing, best case, in research | One model and 560 runs in a constructed support organisation |

Read our paper: [The Future of the Organization with Collective Intelligence](https://aisquare.studio/research/collective-intelligence?utm_source=github&utm_medium=org_profile).

## Open source

| Project | What it does | Get started |
|---|---|---|
| [**rlx**](https://github.com/AISquare-Studio/rlx) | Our manager for Claude Code and Codex coding agents. Give it one goal: it runs coders, testers and reviewers, and merges only after a person approves and every CI check is green. MIT, `aisquare-cli` on PyPI, [gorlx.ai](https://gorlx.ai). | `curl -fsSL https://aisquare.studio/rlx/install.sh \| sh` |
| [**AutoQA**](https://github.com/AISquare-Studio/AISquare-Studio-QA) | A GitHub Action that turns plain-English test steps in a pull request into Playwright tests. | [Quick start](https://github.com/AISquare-Studio/AISquare-Studio-QA#quick-start) |
| [**pipe**](https://github.com/AISquare-Studio/pipe) | An anything-to-anything connector framework. Each service implements one Source or Sink instead of N² bespoke integrations. | `pip install aisquare-pipe` |
| [**Evals++**](https://github.com/AISquare-Studio/evals-plus-plus) | Preview. A Claude Code plug-in that finds the everyday inputs your agent gets wrong and keeps the ones you confirm as eval cases. | [Install](https://github.com/AISquare-Studio/evals-plus-plus#install) |

## Get involved

- **Questions and ideas:** our [Discord](https://discord.com/invite/8tJ3aCDYur), or Discussions where a project has them.
- **Bugs and pull requests:** in each project's repository.
- **Security:** report a vulnerability as the project's SECURITY policy describes. See our [trust center](https://trust.aisquare.studio/?utm_source=github&utm_medium=org_profile).
- **Team and careers:** researchers and engineers who turn research into working systems. [Meet the team](https://aisquare.studio/about?utm_source=github&utm_medium=org_profile).

<p align="center">
  <sub>AISquare Studios Inc. · Palo Alto, California · <a href="mailto:bots@aisquare.studio">bots@aisquare.studio</a></sub>
</p>
