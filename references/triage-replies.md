# Triage replies, follow-ups, and program comments

Load this before drafting a reply to a triager follow-up, a program comment, a duplicate or N/A dispute, or a retest request on a submitted report. `SKILL.md` selects this file; its voice, PoC, and source-fidelity sections still apply.

## Before drafting

- Read the relevant exchange and available submission and proof before drafting; identify missing context needed to answer rather than guess.
- Full-report intake, report-file requirements, and submission-package gates apply to a new report, not automatically to a follow-up. Do not require a full report, fixed headings, or repeated impact when they do not help answer the question.
- Edit the report file only when a revised report is requested; then load `references/editing-existing-report.md`.

## Write the reply

- Use the same plain, direct, minimal voice as the main submission. Answer the actual question first and include only the clarification, correction, or evidence needed.
- Refer to the finding as "my report" or "this report," not by its report ID.
- Distinguish observed results from inference and unverified claims; correct previous errors plainly.
- Write each authored prose paragraph on one source line and let the renderer wrap it. Use no em dashes in authored prose. Preserve literal shareable requests, commands, payloads, logs, and quoted evidence exactly as captured.
- Omit or mask sensitive fields and make the omission clear; use recipient-supplied authentication where needed.

## PoC in a reply

- Include a PoC only when it helps the recipient reproduce or understand the point. Prefer a short request, `curl` command, or code snippet with required prerequisites and the decisive observed result.
- When custom infrastructure is needed, prefer an approved owned hosted artifact and a `curl` command pointing to it where feasible and helpful. Verify recipient access when possible and accurately state access, dependencies, and availability; do not imply an unverified URL is accessible. Do not publish or host without authorization.
- Never expose live credentials or private data, and do not claim an untested PoC was verified.
- When they say it doesn't reproduce, find out why before explaining the bug again. Ask for the report the PoC prints when it fails, or fix the PoC so it prints one. Give them the likeliest cause and a fix they can click through, never a console snippet to try.
- Any PoC you create or revise for a reply, including a short `curl`, MUST load `triager-first-poc-authoring` and `poc-tooling-policy` first; `SKILL.md` PoC rules and the applicable existing proof-packaging guidance own the rest, so do not invent another threshold.

## Deliver

- Before delivery, reread the reply for paste-ready wording, accuracy, accessible evidence, and necessary context.
- State whether it is a draft or was actually posted; drafting a reply does not authorize live testing or external submission.
