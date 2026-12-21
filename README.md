# bunny-report-and-triage

`bunny-report-and-triage` is a fork of Sequester-AG/bug-bounty-triage for evidence-led FID packet report triage and optional separately authorized validation.

It is designed to help an agent:

- draft from populated `EVIDENCE.md` in the ledger-resolved finding packet and linked proof without live testing by default;
- reproduce findings end to end only under a separate authorized live assignment;
- separate observed evidence from inference;
- reject weak or non-actionable reports before submission;
- pursue the highest defensible impact without overstating severity;
- keep each report independent: prove every claim from its own FID packet and never cite another report, FID, or another report's validation; and
- produce concise, evidence-heavy Markdown reports for bug bounty platforms.

## Responsible use

Use this skill only on systems you own or are explicitly authorized to test. Invoking the skill does not grant permission to test a target, exceed a program's scope, access unrelated data, or perform destructive actions.

Do not copy live secrets or unrelated private evidence into generated reports. Review generated files before sharing or committing them, and follow the applicable bug bounty program's rules.

## Installation

### Skills CLI

```bash
npx skills add ghostonbutterbread/bunny-report-and-triage --skill bunny-report-and-triage
```

### Codex

```bash
git clone https://github.com/ghostonbutterbread/bunny-report-and-triage.git ~/.codex/skills/bunny-report-and-triage
```

### Agent skills directory

```bash
git clone https://github.com/ghostonbutterbread/bunny-report-and-triage.git ~/.agents/skills/bunny-report-and-triage
```

## Supporting skills and CLIs

The full live-validation workflow uses the `chromium-test` skill for the provisioned Chromium browser and the `mail` skill for verification messages in approved owned mailboxes. Select account identities under `email-access-policy`; `mail` does not create disposable inboxes. Any PoC the skill's user creates or revises, from a standalone script to a fixed inline `curl`, requires `triager-first-poc-authoring` and `poc-tooling-policy`; it still needs authorized effect validation and reviewer-supplied authentication. The fork does not substitute its own PoC authoring guidance when those skills are unavailable.

## Usage

For a triager follow-up or program comment, provide the relevant exchange and available report and proof. The skill answers in the original submission's concise voice without requiring a full report or posting the reply. It refers to the finding as "my report" or "this report," not by its report ID. A PoC is optional and follows the applicable authoring and authorization rules.

For a new report, invoke the skill with an absolute source path inside the ledger-resolved finding packet and its linked ledger context/proof:

```text
Use $bunny-report-and-triage in report-only mode on <absolute path to ledger-resolved EVIDENCE.md> and its linked ledger proof. Check the populated Verified claim and exact evidence-index pointers before writing. Do not test live. Create only <resolved-packet>/<target-domain>-<vuln-type>-<FID>.md when supported; do not create REPORT.md or SUBMISSION.md.
```

An existing `REPORT.md` or `SUBMISSION.md` in the same packet may instead be selected as a legacy source, provided its proof pointers resolve. Neither file is required or created for new findings. For separate live validation, provide current authorization, scope, and the unresolved proof question; absent that, the skill reads only existing evidence and labels unverified steps.

## Output

For a verified, populated finding with resolvable evidence-index pointers, the skill creates only one new Markdown report named from the target, vulnerability class, and **exact ledger FID**, such as:

```text
reports/D15-api-idor/example-com-idor-D15.md
```

A new report never overwrites a previous report, edits the source, ledger, PoC, or canonical files, or is written from a pending scaffold. Internal triage commentary stays outside the report file.

The report has five sections: **Summary**, **Why it exists**, **Steps to reproduce**, **Impact**, and **Remediation**. The report gives triage what they need to reproduce and fix the bug, and no more. The Summary is three sentences, one each for what the bug is, how it happens, and the impact (what the attacker gets). Why it exists gives the root cause for a technical reader. Steps to reproduce must still let the triager reproduce it. A short Program-required details list is added only when the program asks for extra fields. Proof values and negative controls stay in the report; narrative that is not proof, such as investigation history, stays in `EVIDENCE.md`.

To edit an existing report, load the skill first and edit that file in place; it covers reports named in the request or delivered in the task, not other reports an agent happens to see. The edited report must follow the current template and keep every proof value and negative control; a restructure, or any change to a submitted report, first copies the old text to `_archive/<report-name>.pre-rewrite-<UTC timestamp>.md` in the same packet. Triager feedback on a submitted report is answered as a follow-up.

Every report write or edit loads the skill first: the Board `STARTER.md`, a new FID-named report, and any change to an existing report or its PoC text. Each report proves only its own FID. Never reference another report or FID in the submission file, STARTER, or report artifact, and never write notes such as "prior report", "not re-run here", or another report's valid, invalid, or unvalidated status. A related report is compared only for chat/EVIDENCE duplicate analysis. If this finding's claim needs a chain previously shown in another report, re-run that chain for this FID under separate live authorization and record the run; otherwise claim only the effect this FID independently demonstrated.

Authored prose in the submission report and triage summary uses plain hyphens, no em dashes; literal commands, payloads, URLs, and quoted evidence stay unchanged.
Keep each authored paragraph on one source line without manually wrapping it; preserve literal evidence line breaks. The report's **Prerequisites** are short bullet points. **Proof of Concept** uses a recorded request-level curl when appropriate, with browser-to-shell harvest for reviewer-specific non-secret values; a recorded standalone `poc.<ext>` beside `EVIDENCE.md` is referenced with its exact invocation and manual replay only when the existing evidence supports it. Optional screenshots and supporting artifacts belong in `evidence/` and are described in `EVIDENCE.md`. Report-only work does not create new PoC behavior or execute a PoC; it may copy a recorded request into the report with only reviewer authentication or ID variables changed, and a new value-harvest snippet is marked unverified unless it was run. A separately authorized PoC-authoring task follows `triager-first-poc-authoring` and `poc-tooling-policy`, including final-artifact effect verification. Reviewer authentication is supplied at runtime, not embedded in the shareable report. This trial fork is not automatically integrated into the canonical BBH reporting pipeline.

## Repository contents

- `SKILL.md` — skill metadata, mode selection, and the complete new-report path: intake, source fidelity, PoC rules, readiness gates, severity, report template and rules, and the triage decision
- `references/triage-replies.md` — triager follow-ups, program comments, duplicate or N/A disputes, and retest replies
- `references/editing-existing-report.md` — changing an existing submission report
- `references/live-validation.md` — separately authorized live validation and live escalation
- `references/escalation-paths.md` — escalation prompts by vulnerability class and chaining, loaded in Phase 4
- `tests/test_skill_contract.py` — static contract checks (`python3 -m unittest discover -s tests`)
- `LICENSE` — MIT License

## License

MIT
