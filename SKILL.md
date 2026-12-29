---
name: bunny-report-and-triage
description: "Use to write or edit reports, triage, follow-ups, comments."
argument-hint: "<report evidence and ledger context, an existing report to edit, or relevant follow-up exchange and proof>"
allowed-tools: [Read, Glob, Grep, Bash, Write, Edit, Agent, WebFetch, WebSearch]
---

# Bug Bounty Report Triage, Validation & Severity Escalation

## At a glance

- **What:** Writes one paste-ready, FID-named submission report from a verified finding packet, plus a chat-only triage decision. It also owns edits to submission reports, triager replies, and separately authorized live validation.
- **When:** Populated `EVIDENCE.md` needs a submission or Board starter, an existing submission report or its PoC text needs a change, or a triager or program comment needs an answer.
- **How:** Pick the mode below. A new report runs Phases 1-6 in this file, report-only by default: check the proof, gate readiness, weigh impact, write the report create-only, then give the triage decision.
- **Principle:** Give triage what they need to reproduce and fix it, and no more.
- **Done when:** the report and its PoC are real files in the finding's folder, and *Put it on the Board* below comes back with no problems. That goes for edits too.

**Load this skill before writing or editing any report.** Every report write or edit runs through this skill: the Board `STARTER.md`, the FID-named submission report, a legacy `REPORT.md` or `SUBMISSION.md`, and any request that changes report text after a PoC improvement, report comparison, or wording fix. For edits, load `references/editing-existing-report.md` as the mode table below directs. Do not write or edit a report from another skill's or agent's template.

## Pick the mode before drafting

| Task | Load before you start |
|---|---|
| New report from a verified FID packet | Nothing else: this file holds the whole path. Phase 4 loads `references/escalation-paths.md`. |
| Initial Board-visible starter after ledger/FID capture (before a submission-ready report) | Nothing else: read the Starter mode section below; it is not the Phase 5 report. |
| Reply to a triager follow-up, program comment, duplicate or N/A dispute, or retest request | When replying to a triager or program, load `references/triage-replies.md` before drafting. |
| Change an existing submission report, including an impact or severity update and PoC wording or steps | When changing an existing report, load `references/editing-existing-report.md` before editing; this includes a PoC improvement or comparison that changes report text. If the change follows a newly proven higher impact, load `impact-reframe` first so its PoC and report update together. |
| A separate assignment explicitly authorizes live validation or live escalation | When live testing is separately authorized, load `references/live-validation.md` before testing. |

## Required on every new report

These are explicit behavioral requirements. Each line points to the section that owns it. The same gates and the independent-report rule apply when editing an existing report.

1. Stay report-only unless a separate assignment authorizes live testing (Report-only boundary).
2. When proof is missing, stop and name the gap; never polish a scaffold into a report (Phase 1, Phase 3).
3. Before writing or changing any PoC, inline `curl` included, load `triager-first-poc-authoring` and `poc-tooling-policy` (PoC rules).
4. Write exactly one FID-named report, create-only, in the ledger-resolved packet (Phase 5).
5. Before delivery, run the paste test, the source-fidelity and privacy test, and the Knowledge-Assumption Audit on the whole file (Phase 5).
6. Give the Phase 6 triage decision in chat, whether or not a report was created.
7. Prove every claim from this FID's own packet, and never cite another report, another FID, or its validation (One report, one independent finding).
8. Write every proof section, manual or automated, as short numbered steps (PoC rules).

## ONE REPORT, ONE INDEPENDENT FINDING

This section is an explicit behavioral requirement for every report artifact, including the Board `STARTER.md`, the final submission, and edits: triage evaluates this report on its own proof, and a related report must never stand in for it.

- **Each report proves only its own FID.** Use only proof recorded in this FID's packet or proof explicitly linked to this FID. A similar report, even on the same host, origin, endpoint, or downstream impact chain, is a separate finding: it is not this FID's proof and its validation does not transfer.
- **Never reference another report.** Do not name another report or FID, and do not write "same as ...", "prior report", "prior verification", "previously verified", "not re-run here", "validated elsewhere", or any other wording that imports another report's validation or status in the submission file, STARTER, or any triager-facing report artifact. Reports never mention one another. When a fact limits this finding, state this report's own limit without pointing at another report.
- **Validate independently.** If this report's claim depends on a link previously shown in another report (for example, a same-origin token-theft chain), re-run that link for this FID under separate live authorization (Phase 2) and record the run in this FID's packet. Re-running only the first hop does not revalidate the chain. If the chain was not re-run for this FID, claim only the effect this FID independently demonstrated and score severity from that effect; do not borrow the other report's impact or a severity built on it. In report-only mode you cannot re-run it: keep the unverified chain out of the demonstrated claim, name the gap, and send it back to the finding owner for separately authorized validation.
- **Comparison stays outside the report.** Comparing two reports for root cause, fix, or duplicate risk belongs in chat and, when useful, `EVIDENCE.md` as internal duplicate-risk context. It can support the chat triage decision, never a claim or validation note in the submission file or STARTER.

## Report-only boundary

Act as a rigorous bug bounty triager. The default FID-packet task is **report-only**: read the populated `EVIDENCE.md` in the ledger-resolved finding packet and its linked ledger context/proof, then author the report from recorded observations. Do not contact a target, run a PoC, create an account, or seek escalation live from this invocation; a skill invocation alone does not grant permission to test, and Phase 2 owns the separately authorized exception. Never label a finding confirmed or submission-ready solely because a draft or ledger says it works; trace exact proof pointers and report unresolved links. Distinguish recorded results, independently reproduced results, inferences, and untested possibilities.

## REPORT AUDIENCE AND INFORMATION DENSITY

This section owns voice, density, and formatting for the report, the Phase 6 summary, and replies.

**Give triage what they need to reproduce and fix it, and no more.** Steps must still let triage reproduce the bug: never cut a non-obvious prerequisite, target-specific action, value source, or success condition to save words.

Write for a technically capable security triager who understands HTTP, curl or Burp, browser developer tools, redirects, JSON, and common vulnerability concepts. Assume the triager has no prior knowledge of the target product, its role model, the affected feature, the reporter's lab, or any custom infrastructure used by the PoC.

- Do not teach standard security tooling or narrate routine actions. Explain only the product-specific and lab-specific facts needed to reproduce the issue: feature location, product-specific roles, authentication-value source, custom network placement, and any non-obvious prerequisite.
- Write colloquially, like a person speaking to a technical triager: plain, direct sentences rather than stiff boilerplate, buzzwords, or legalese. Keep the tone professional and every technical claim precise.
- Prefer exact commands, requests, short scripts, paths, and expected outputs over explanatory paragraphs.
- Cut filler, generic transitions, tutorial text, repeated evidence, narrative storytelling, and self-references such as "I found", "I tested", or "during my research"; state the facts. Narrative a triager would skim past, such as investigation history, essays on why other controls do not help, and victim-view walkthroughs, belongs in `EVIDENCE.md`; when one sentence of it is needed to prove the claim, put that sentence in the section it supports.
- Do not narrate ownership or authorization of the tested account or behavior. Name victims, roles, and relationships when needed to understand or reproduce the finding.
- A capable triager must not need to guess a target-specific step, invent custom infrastructure, or ask where a required value comes from.
- Keep paragraphs 1 line, don't manually create the line breaks. Preserve necessary line breaks in code, requests, responses, and other literal evidence.
- **Hyphens, not em dashes**: in authored prose, use ` - ` instead of an em dash, or rewrite the sentence; check the report and the Phase 6 summary before delivery. Preserve literal commands, payloads, URLs, or quoted evidence exactly; typography does not override source fidelity.

$ARGUMENTS

---

## STARTER MODE (PRE-REPORT BOARD ENTRY)

Use this only after the finding has a real ledger FID and its `EVIDENCE.md` is populated with the verified claim and exact proof pointers. It creates the early Bounty Board entry; it is not a submission report and does not relax Phase 3.

Starter is a quick validity check, not a draft of the final report: every statement must be grounded in this FID's recorded evidence with exact pointers, and anything not yet proven is marked `impact pending` or an open link. Its structure and framing are provisional; the final report can restructure them once impact work is complete.

- Write exactly one new file `<resolved-packet>/STARTER.md`, create-only. Do not create `REPORT.md`, `SUBMISSION.md`, or the final `<target-domain>-<vuln-type>-<FID>.md` here.
- Keep it short: FID, one-line title, class/asset, the verified claim, exact evidence-index pointers, impact proven so far (or `impact pending` with named open links), and a clear `Status: starter - not submission-ready` line. Do not put secrets, unapproved private content, new PoC behavior, or live-test claims in it.
- Do not register `STARTER.md` through `finding_report.py`; it is not `report_path` and never implies submission readiness. Board lists it from the packet until the final FID-named report exists; then the final report becomes the packet's main report and `STARTER.md` stays as a packet file.
- Return the path and what is still missing for the final report. When you write the final report, finish with *Put it on the Board*.

## PHASE 1: INTAKE

Extract from the selected FID packet source (`EVIDENCE.md` by default). Existing `REPORT.md` or `SUBMISSION.md` in the same packet remains a supported source when explicitly selected; neither is required for a new finding and neither is generated by this skill.

- **FID and provenance**: exact packet directory name; linked ledger finding identity, status, and proof references; `## Claim and status` and `## Evidence index` in `EVIDENCE.md`
- **Target**: domain, app, API
- **Vuln class**: CWE (IDOR, XSS, SSRF, SQLi, Auth Bypass, etc.)
- **Endpoint**: URL, route, parameter
- **Claimed severity**: Critical / High / Medium / Low
- **PoC**: steps, requests, payloads
- **Claimed impact**: what the reporter says happens
- **Root cause**: the code, configuration, or design decision that lets the bug happen, and whether it was seen in source or inferred from behavior
- **Program** (if supplied): platform, program name, relevant constraints
- **Target-specific prerequisites**: product version/build, feature location, required role, and how required authentication values are obtained
- **Custom test infrastructure**: network placement, listeners/services, commands or scripts, ports, and replaceable values

If information is missing, continue analyzing the supplied evidence and ask only for the specific missing input.

**Packet and FID.** Require an exact, real ledger-linked finding packet and source path. Obtain its FID verbatim from the canonical ledger (including case and punctuation); the packet directory must be either the stored `report_dir` (`<FID>-<frozen-vulnerability-slug>`) or a legacy `reports/<FID>/` packet. Check any FID in the source and report filename against the ledger FID; stop on a conflict rather than guessing or normalizing. If a pasted source has no packet path, ask for the path before writing. Follow only explicitly linked ledger context and proof for this FID; do not infer evidence from neighboring findings. If a linked record or attachment is unavailable, name the missing pointer rather than fabricate its contents. Another report or FID, even when linked from `EVIDENCE.md` as impact context, is not proof for this FID: only proof recorded for this FID counts (One report, one independent finding).

**Populated, not scaffold.** For `EVIDENCE.md` intake, first verify it is **populated**, not the create-only scaffold: `## Claim and status` must state a specific `Verified: ...` claim, and `## Evidence index` must contain exact, resolvable pointers to decisive recorded observations (including independent effect verification where the claim requires it). Reconcile the attacker prerequisites, request/response or browser trace, control or limitation, PoC reference, and ledger identity with those pointers. A `Pending` field, a bare status code, a hypothesis, a link to missing proof, or a ledger status alone is not verification. If the demonstrated claim or a load-bearing pointer is missing, stop before report creation, identify the gap and FID, and return it to the finding owner; do not create a polished report from a scaffold. A load-bearing pointer must resolve to proof recorded for this FID; a pointer to another report or FID does not verify this finding. For legacy `REPORT.md` or `SUBMISSION.md` intake, require the same demonstrated claim and exact evidence pointers from the selected packet/linked proof before calling the output submission-ready; the draft's assertions alone are insufficient.

## SOURCE FIDELITY — PRESERVE PROOF, NOT REPORTER AUTH

This section owns proof preservation and secret handling. It is an explicit behavioral requirement: a dropped control weakens the claim, and a leaked credential harms its owner. The selected source, linked ledger context, and cited proof are provenance to check, not independent guarantees of truth.

- **Preserve material shareable evidence.** Account for every supplied concrete **shareable, non-secret** value needed to support or limit the claim, including negative controls, and preserve it exactly in the report or a triager-accessible attachment. This covers values captured during authorized live validation. Do not silently omit a material safe proof value just because a shorter excerpt was chosen, and do not weaken a runnable PoC by replacing the exploit payload or observed safe effect with non-executable placeholders.
- **Reviewer-run input exception.** For a reusable command or PoC, the reviewer's Cookie header (or other required authentication), their webhook URL, and reviewer-owned fixture IDs are runtime inputs, not substitutes for observed proof. Obtain reviewer authentication at runtime and discover their owned IDs where possible, rather than copying reporter credentials or unrelated fixture IDs. This exception does not change exploit payloads, target endpoints, safe observed responses, negative controls, or impact claims.
- **No reporter credentials.** Never put the reporter's live session Cookie or other live credential into the shareable report, an attachment, the BBH `EVIDENCE.md` packet, a command, or a standalone PoC. Do not copy credentials, tokens, or unrelated PII into the report. Retain restricted originals only in an approved private evidence location outside Shared and outside shared report packets, never in BBH `EVIDENCE.md`.
- **Private non-authentication content.** Do not copy **unapproved** private response content into the report. An excerpt of private non-authentication response content may be included only when the user specifically approves that excerpt for this report and the program and storage rules allow its disclosure; minimize unrelated fields. Treat any redaction permission as limited to the exact values and report named by the user; do not carry it into another report, artifact, or later request.
- **Stop when proof cannot be shared safely.** If a supplied request or response contains a live secret or protected content needed for proof, stop before placing the restricted original in the paste-ready report. For non-authentication private content only, use a specifically approved, minimized excerpt if the program and storage rules permit it; otherwise obtain an authorized secret-free observation. If neither route proves the claim safely, state the blocked claim and do not deliver a ready report; never change the observed result to fit safe proof. A disclosure decision never authorizes copying a live credential or unrelated private data.

Rule 10 checks all of this against the finished report before delivery.

---

## PHASE 2: LIVE END-TO-END TESTING (SEPARATE AUTHORIZATION ONLY)

**Skip Phase 2 entirely in report-only mode.** Treat the recorded proof as prior evidence, not a new test. A separate assignment must explicitly authorize live testing under current scope, ownership, side-effect, and program rules before independently reproducing the finding end to end; when it does, load `references/live-validation.md` before testing. If testing is not authorized or cannot be completed, assess the cited existing proof and identify exactly what remains unverified; never claim a test occurred when it did not. To validate a chain that another report previously showed, execute each link for this FID and record the observations in this packet; a prior report's run is not a test of this finding.

## POC RULES

This section owns PoC handling in every mode of this skill. It is an explicit behavioral requirement: an unreviewed PoC can mislead a triager or carry a live credential.

- **Load the authoring skills first.** Every PoC you create or revise MUST load `triager-first-poc-authoring` and `poc-tooling-policy` first, whether it is a standalone `poc.<ext>`, browser JavaScript, a manual replay, or an inline `curl`, even a fixed request with no reviewer-specific values. `triager-first-poc-authoring` owns PoC authoring, value harvest, Cookie/JSON input, and final-artifact end-to-end readiness. If the required authoring skill is unavailable, stop before calling the affected PoC or its report ready and name the missing dependency; do not improvise a replacement. Finish the report and PoC together and keep inline proof in the report.
- **Loading authorizes nothing.** Loading this skill or the authoring skills does not authorize creating new PoC behavior or running a PoC. In report-only mode, use only existing recorded PoC material, including the faithful copy below. Missing proof or authorization is a named gap, not a ready package.
- **Faithful copy.** Copying a recorded request into the report, changed only to take reviewer runtime authentication, harvested-ID variables, or the reviewer's webhook URL in place of ours, counts as writing a PoC, and the recorded run satisfies the readiness gate for that copy. That faithful copy is allowed in report-only mode. A new value-harvest snippet is not covered by the recorded run: in report-only mode, give the exact page or field the reviewer reads the value from, or include the snippet marked unverified with the package kept YELLOW. Any other change in what the request does makes it a new PoC that needs an authorized run; that includes turning a recorded `alert` into a payload that takes over the account or sends data out, so in report-only mode keep the recorded payload and say in chat which stronger run is still to do. The recorded request and its run must belong to this FID's packet or proof linked to this FID; a similar recorded request from another report is a new PoC here and needs its own authorized run.
- **New or changed PoC.** If separately tasked to author or change any PoC (standalone, browser JavaScript, inline `curl`, or manual replay), choose the reviewer-facing format that reproduces the validated effect with the least reviewer setup, and follow both skills through authorized final-artifact effect verification before calling it ready. If authorization, side effects, or prerequisites block that test, mark the new PoC not ready and leave the package YELLOW.
- **Existing guided PoC.** Inspect the finished PoC's setup, requests, output, and failure paths against recorded proof and manual replay. Do not execute it in report-only mode; a prior verified run supports only the recorded claim, not a newly changed artifact, and a run recorded in another report does not support this FID.
- **Numbered steps, manual or automated.** This is an explicit operator requirement. Every proof section is a numbered list of what the reviewer does, one action per step, straight to the point: run this, paste your webhook, open this link, paste the token back, here's what you should see. An automated PoC gets the list too, so the reader knows what's coming before they run it. Don't bury an action in a paragraph. How the exploit works goes in Why it exists; what the script does inside, run transcripts, and troubleshooting stay in `EVIDENCE.md` unless a step needs them.
- **No console snippets as a check or a fix.** This is an explicit operator requirement. In the report, never tell the reader to paste JavaScript to check their setup or to fix a proof that didn't run. They read it as a step of the attack, and an attack where someone has to paste code has no impact. Write prerequisites as things a person does, such as "Sign in to the test account" or "Turn off the ad blocker", and let the PoC check them and say what's missing. After a failed run the PoC itself may print a snippet to run by hand, labeled the way `triager-first-poc-authoring` says; it doesn't go in the report's steps. A snippet the attacker runs in their own signed-in browser as part of the proof is fine; say whose browser it is.
- **Show the path to the most impact.** This is an explicit operator requirement. The proof walks from the bug to the strongest effect this FID has proven, and shows what matters to triage. For XSS, script running is the start: show the account change, the takeover, or the data it gets. A quick `alert(document.domain)` is fine as the Manual Reproduction check that script runs; it's the main proof only when nothing stronger is proven.
- **Webhook when data has to come back.** If the attacker needs data sent out to use it or to show it was taken, such as a token or PII, prove it with a hit on the reviewer's webhook and say what should land there. If the payload does the damage itself, show the changed state instead. Never put our own webhook URL in the report. `triager-first-poc-authoring` owns how.
- **Manual steps, a PoC, or both.** This is an explicit operator requirement. Ask: can someone see the bug in two or three steps, with just a browser or one `curl`?
  - **Yes:** write those steps as Manual Reproduction. LFI shows the file, SSRF shows an internal host answering or a hit on the webhook, XSS shows the alert. If the full impact takes more steps than that, automate it in Proof of Concept.
  - **No:** leave Manual Reproduction out. When the bug needs a server, timing, or a long chain, doing it by hand is the hard part, so the PoC is the walk-through. It prints each step as it runs, with the request, the answer, and a `curl`, so triage can take it one step at a time or watch it through `--proxy`.
- **Payload proof first.** When a URL, pasted payload, or attached file proves the claim by itself, show that literal and do not create a script. Put the payload, the exact place to open, paste, or submit it, and what they should see (the changed state, the webhook hit, or the visible result) in Manual Reproduction.
- **Scripts prove only the steps the payload cannot.** When the proof needs encoding, browser-session requests, a request/response comparison, stored-state seeding, or escalation, choose the artifact using `triager-first-poc-authoring`: inline browser JavaScript while it stays readable, attached `poc.js` when long, `attacker.html` for an attacker-origin page, or `poc.py` for listeners, simultaneous sessions, race timing, devices, or cross-origin/server-side steps. Short JavaScript can sit inline in Proof of Concept; Python is always attached as `poc.py` and never pasted into the report. Never place the same script both inline and attached. Do not add a script that repeats what the payload already proves.
- **Name each proof section by what it proves.** Use `#### Manual Reproduction - <base proof>` for the hand-run payload, URL, or file, and `#### Proof of Concept - <escalation proof>` only when an automated artifact adds proof or performs the escalation. If both sections would prove the same thing, keep Manual Reproduction and drop the other.
- **Request-level replay.** For a single request-level proof, use `curl` with runtime-auth placeholders and the observed response, not a script that merely sends one request. For reviewer-specific non-secret values, including a single ID, follow the owning skill's browser-to-shell harvest (DevTools to shell) when a safe browser read is available; otherwise give the exact alternative source. An ID alone does not require a standalone file.
- **Dependent setup uses the guided artifact.** For dependent requests or nontrivial stateful setup, use the `triager-first-poc-authoring` artifact and a separate `poc.<ext>` alongside the report in the ledger-resolved finding packet. The reviewer must not find IDs the PoC can derive: discover target-specific IDs from authorized owned fixtures, send the dependent requests in order, and verify the claimed effect rather than an HTTP status alone. Follow the owning skill for manual handoffs, safe cleanup, and JSON Cookie input. An authenticated CLI PoC obtains the Cookie header for a session-based target, or a Bearer token or API key when the target uses one, at runtime rather than embedding the reporter's credential; it supports `--proxy URL` across all target requests.
- **Destination.** Keep the ledger-resolved FID packet destination (including historical `reports/<FID>/` packets).

---

## PHASE 3: SUBMISSION READINESS

Never submit a report you wouldn't bet the account on: one N/A closure can lead to a ban, so when in doubt, don't submit. **If the evidence or report fails this gate, STOP before creating the FID-named output.** Tell the user what is missing; do not submit. A populated `EVIDENCE.md` is necessary but not sufficient: check the exact index IDs against the underlying observations, including independent effect verification and material negative boundaries. The ledger and a prose `Verified:` label cannot substitute for those observations.

Do not require a program-policy lookup or treat an inaccessible private program policy as a blocker. Apply relevant scope or reporting constraints only when the user has supplied them or they are otherwise already known.

### Auto-Reject — ANY of these = DO NOT SUBMIT:

- Informational only (missing headers, version disclosure, verbose errors with no data leak)
- Best practice violation without exploit (missing rate limit, missing CSP with no XSS)
- Self-XSS with no delivery vector
- Clearly outside scope under constraints the user has supplied
- Requires victim to do unrealistic things (install malware, paste into console)
- Scanner output with no manual validation
- Theoretical — no working PoC, "could potentially" language
- Already patched / public CVE
- DoS via resource exhaustion (unless catastrophic)
- Missing SPF/DKIM/DMARC
- Clickjacking on non-state-changing pages
- CSRF on logout or non-sensitive actions
- Open redirect without chain
- Host header injection without cache poisoning PoC
- User enumeration alone (unless program explicitly accepts it)

### XSS

Show the recorded vulnerable path and its observed result as the proof of concept. Developer tools may inspect results or show requests, but JavaScript run independently in the console does not prove XSS or an XSS-driven effect. If the evidence does not connect the effect to the XSS path, return the gap to the finding owner for revalidation; do not claim the effect was verified.

### Reproduction-Completeness Gate

A supported vulnerability is not yet submission-ready if a capable triager would have to guess any non-standard setup or target-specific step. Mark it YELLOW until the report includes, where applicable:

- the exact affected product version/build and feature location;
- for a bug in a mobile app's own code, proof that it still works on the newest store build, checked the day the report is written (`apk-testing`), or the program rule that accepts an older build;
- the minimum required role and a compact explanation of any product-specific role name or numeric role ID;
- how to obtain each target-specific token, cookie, identifier, or other required value;
- the placement and reachability requirements for custom test hosts;
- a runnable command or script for custom listeners or services;
- the decisive request, response, service log, and success condition; and
- a clear indication of which addresses and values the triager must replace with their own.

Supply each missing operational fact as one sentence, one command, or one evidence block where that is enough; do not add tutorials for standard tools. PoC readiness follows PoC rules.

### Verdict

- **GREEN**: Decisive cited prior proof recorded in this FID's packet (or separately authorized independent end-to-end testing) supports the vulnerability, impact, and reproducible PoC. In report-only mode label this run `Tested: NO` even when prior proof suffices. A chain validated only in another report is not GREEN proof here: keep the claim to what this FID proved, or mark the chain YELLOW with the gap named.
- **YELLOW**: Testing is partial, impact is borderline, or an important link remains unverified. Continue testing or strengthen the evidence.
- **RED**: Current evidence does not support submission. If it does not reproduce, say so immediately rather than polishing a dead finding. Tell the user why and what would need to change.

---

## PHASE 4: ESCALATION (MAXIMIZE BOUNTY)

For every confirmed finding, reason about the maximum defensible impact: pursue every credible path that could materially change severity, including privilege, tenant scope, write access, persistence, and chaining, and seek the highest severity the evidence supports. Before setting severity, load `references/escalation-paths.md` and check the entry for this finding's class and the chaining list. In report-only mode those are read-only hypotheses against the existing pointers: do not test a chain live or contact a target. Any later live escalation requires separate explicit authorization, scope, and side-effect review. Escalation is not fabrication: claim only impact you proved or that logically follows from confirmed behavior, keep confirmed impact, supported inference, and untested possibilities separate, and never increase severity by assertion alone.

### CVSS Rescoring

If CVSS is required, calculate the highest CVSS 3.1 score supported by the recorded path and prerequisites. Set each metric from the evidence: authentication needed for the chain affects PR, a victim opening stored XSS generally affects UI, and cross-tenant access alone does not establish changed Scope. Assign high confidentiality, integrity, or availability impact only when the demonstrated reach warrants it. Explain any severity claim that depends on a strongly supported inference.

---

## PHASE 5: GENERATE SUBMISSION REPORT

### Output file

This is an explicit behavioral requirement: the FID-named file is the only new report artifact, and a wrong path or overwrite corrupts the packet.

- **Write exactly one new file at `<resolved-packet>/<target-domain>-<vuln-type>-<FID>.md`**, for example `reports/D15-api-ssrf/api-target-io-ssrf-D15.md`, only after the Phase 3 gate passes on a populated verified claim with exact proof pointers. Derive the upstream-style domain (dots replaced with dashes) and vulnerability class from the verified source, then append the **exact ledger FID** before `.md`; do not normalize the FID or invent a target/class. If those fields are unresolved, stop and ask.
- The output is the fork-authored report. Never create `REPORT.md` or `SUBMISSION.md` for new findings, and the file's existence does not mean it was submitted. One vuln per report unless bugs chain together for compound impact.
- Resolve the source and output against the same approved real ledger-linked packet; never construct its path from the current title or an unverified directory label. Resolve an explicitly linked canonical BBH ledger at `<lane-root>/ledgers/ledger.json` (or its linked `findings.jsonl`) under the lane root identified by `context/target_profile.json`; a synthetic packet-local ledger is allowed for a local-only fixture. Do not treat an arbitrary sibling file as a ledger.
- For every source, ledger, and proof pointer, walk the approved root and every path component beneath it with `lstat` (or equivalent): reject symlinks in intermediate directories and leaf files and require the resolved path to remain under its designated root. Proof belongs to the owning FID packet or a separately approved private evidence root; canonical ledger belongs only to the lane's `ledgers/` path and must identify this FID. Do not traverse another FID, or use a private restricted original as a shareable attachment. Reject a symlinked `reports` parent, packet, or candidate output too.
- The packet must match the ledger's stored `report_dir`, or the exact FID-only legacy packet when the stored path is absent; verify that `evidence_path` is in that same packet.
- Before writing, check the exact output filename does not exist; create exclusively (`open(..., 'x')` or `O_EXCL`), never overwrite or append a timestamp/version suffix. On a collision or unverifiable path, stop rather than writing elsewhere.
- When writing a new report, do not create or edit `EVIDENCE.md`, `REPORT.md`, `SUBMISSION.md`, the ledger, any PoC, another finding, or a prior report; changing an existing report follows `references/editing-existing-report.md`. Record source hashes before and after if feasible. Read back the new report and verify unchanged source and exact path before delivery.

**Submission-only file:** The report file must contain only text the user can paste directly into the bug bounty submission. Keep internal triage analysis, submission advice, confidence ratings, program-policy discussion, research notes, warnings, and commentary to the user outside the report file. Do not add meta sections such as "Triage Context," "Analyst Notes," or "Potential Escalation." Do not include hypothetical impact from a different environment as though it were observed. When a fact limits the actual finding or severity (for example, the tested instance is a demo), state that fact briefly in the relevant Summary or Impact sentence and adjust the claim; never hide a material limitation or append an internal warning block. The submission file also never mentions another report or FID or its validation status: no cross-report comparison, no "prior report", no "validated in ...", and no "not re-run here". State this report's own proof and its own limits (One report, one independent finding). Use plain Markdown with fenced code blocks for copyable values; never put HTML tags such as `<details>` in the report.

### Report Template

Use these five sections, in this order: Summary, Why it exists, Steps to reproduce, Impact, Remediation. Steps to reproduce holds manual steps for a simple bug, a PoC for the full impact, or both (*Manual steps, a PoC, or both* in PoC rules). The numbered lines are examples; keep the ones this finding needs. The `python3 poc.py` block illustrates the attached-Python branch; replace it with the actual artifact's single-line invocation and implemented flags, or with the inline JavaScript or `curl` proof. Rule 6 owns the PoC layout:

````text
## [Plain one-line title: the vulnerability, where it is, and the strongest proven impact]

**Severity**: [Critical|High|Medium|Low] (CVSS 3.1: X.X)
**CVSS Vector**: `CVSS:3.1/AV:X/AC:X/PR:X/UI:X/S:X/C:X/I:X/A:X`
**CWE**: CWE-XXX - [Name]
**Asset**: `[affected URL/endpoint]`

### Summary

[Three sentences, one each, in this order: what the bug is and where it is; how it happens, in plain words; the impact, meaning what the attacker gets, using the strongest proven impact. Leave reproduction detail and investigation history to their own sections; a material limit on the claim may take one clause.]

### Why it exists

[The root cause for a technical reader: the code, configuration, or design decision that lets the bug happen, for example "the callback posts its query string with targetOrigin `*` and never checks the opener". Quote the one decisive snippet, header, or response that shows it. Give the cause at the level the evidence supports: a behavior-level cause labelled as inferred is fine; never invent source details.]

### Steps to reproduce

**Prerequisites**
- [What do they need for this bug? One short line each, no explanations, such as "A Business account", "Two accounts in the same team", "Chrome 159", or "Python 3.8+".]

#### Manual Reproduction - [what this proves]

[For a bug they can see in two or three steps. Numbered, one action each, straight to the point. Leave this section out when it takes more than that. For a stored payload, add the submit step and the victim-view URL.]

1. [Get a webhook URL, for example from `https://webhook.site`. Only when data has to come back.]
2. [Open this URL as the signed-in victim account, with `YOUR-WEBHOOK` swapped for yours:]

   ```text
   [literal payload, URL, or request]
   ```

3. [What they should see: the change on the victim account, the hit on the webhook and what it carries, or the visible result.]

#### Proof of Concept - [what this proves]

[Use when the full impact takes more than the manual steps, or when the bug is too long to do by hand. Still numbered steps: what the reviewer does, in order, not what the script does inside. For inline browser JavaScript, step 1 names the exact entry page, step 2 holds the snippet, and the last step is the expected output. For a standalone artifact, attach `poc.<ext>` and give exactly one command line with only required flags; the script prompts privately for reviewer auth and discovers owned IDs. For inline `curl`, give the request with runtime-auth placeholders and the observed response. Omit this section when Manual Reproduction is the complete proof.]

1. Run this:

   ```bash
   python3 poc.py
   ```

2. [Paste your webhook URL when it asks. Only when data has to come back.]
3. [Open the link it prints in the browser where the victim account is signed in.]
4. [Copy the token that lands on your webhook and paste it into the script. Only when the chain needs it.]
5. [The decisive verified output, for example: it signs in with that token and prints the victim's account ID.]

Flags:
- `--proxy URL` - route all target requests through the reviewer's proxy (CLI PoCs)
- [Other implemented flags only, with a short description; omit this bullet if none]

### Impact

[Bullet points, worst first, one proven impact per bullet, in your own words. Say what happens to the company or its users and why it matters, naming the real things. An action such as a script running is not an impact, and do not retell the PoC.]

- [Account takeover, for example: "Anyone who knows a customer's email can take over their account. The password reset link goes to the attacker, who sets a new password and locks the customer out."]
- [SSRF, for example: "Customer billing data can be read from the internet. The internal billing service answers on `/invoices`, which returns any customer's billing history, and `/staff`, which lists every employee account."]
- [Another way to reach the same bug, for example: "Alternate path: the same takeover works through the invite form, but the customer has to click a link first."]
- [Last, a limit on the whole finding, only if it changes how bad this is, for example: "Changing the password was not tested."]

### Remediation

[1-3 bullet points. Specific fix. No essays.]

- [Primary fix]
- [Alternative mitigation if applicable]
````

Use only these five sections, plus a short `### Program-required details` list at the end when the program asks for extra fields such as source IP or test timestamps. A material limit on the claim goes in one Summary clause or Impact bullet. Proof values and negative controls stay in the report (Source Fidelity); other narrative stays in `EVIDENCE.md` as the audience section says.

### Report Rules

Voice, density, paragraph, and em-dash rules are in REPORT AUDIENCE AND INFORMATION DENSITY; PoC format choice is in PoC rules; proof preservation is in Source Fidelity.

1. **Title and Summary**: The title is one plain line naming the vulnerability, where it is, and the strongest demonstrated impact. For example, use "IDOR in invoice API exposes other tenants' invoices" when the evidence shows that access. Keep CWE chains, qualifications, and bounds out of the title. The Summary is three sentences, one each: what the bug is (and where), how it happens, and the impact (what the attacker gets). The title, the Summary's impact sentence, and Impact carry the worst-case proven impact. If a reader needs the steps or the root-cause section to answer any of those three, rewrite the Summary.
2. **Precise claims**: Use direct language for proven behavior. Label plausible but untested consequences as inferences; do not use certainty to disguise missing proof.
3. **Setup must be executable**: "Configure a listener," "set up a server," or similar prose is insufficient when the PoC depends on custom infrastructure. Provide the runnable command or script, or name an exact attachment and show how to run it.
4. **Placeholders must be actionable**: For every value the triager must replace, state what it represents and where to obtain it. Do not explain obvious substitutions repeatedly.
5. **Steps must not hide work**: In Steps to reproduce, use short numbered steps that assume no knowledge of the target, one action per step when combining actions would make the reader infer missing setup or verification. Put a command, URL, or payload in a code block inside its step. Replace vague directions such as "authenticate," "capture," or "confirm" with the exact target-specific action.
6. **Keep proof beside the action**: Manual Reproduction holds the minimal payload, URL, or upload file and the expected visible result when that proves the vulnerability by itself. Put automation in Proof of Concept only when it adds proof or performs the escalation, name each `####` section by what it proves, and do not duplicate one proof in both sections. For a standalone PoC, attach the actual `poc.<ext>`, give one command line such as `python3 poc.py` using only required flags, list each supported, relevant implemented flag in bullet points beneath it (e.g. `--proxy URL`, `--verbose` only if present), and state its expected verified output. Number the steps around that command: what they paste in, open, and copy back. Leave out what the script does by itself. Inline browser JavaScript keeps the exact entry page, snippet, and expected output. A single request-level proof uses `curl` with runtime-auth placeholders and the observed response; do not wrap it in a redundant file. A browser-only artifact that cannot be invoked from a shell names its exact browser entry action rather than inventing a Python command or CLI flags. Do not ask for project IDs, action tokens, or other values the script can derive. Both paths must prove the same finding and observed effect, and any reviewer-visible output must distinguish a verified effect from a request that merely returned success. Include the method, endpoint, necessary headers/body, authentication source, and observed effect in the relevant section.
7. **Impact is a short bullet list of what this bug does to the company or its users: every impact this FID proved, worst first, one per bullet.** This is an explicit operator requirement. Write it in your own words, for someone at the company who doesn't work in security.
   - **Write the consequence, not the action.** Running a script on a page, reaching a host, or popping an alert is something the attacker did. The impact is what they get from it: the account, the data, the money. If a bullet can't answer "so what?", it isn't an impact, so leave it out. Fold a small leak into the bullet it belongs to. If the action is all this finding proved, say what it gives them on this target and mark that as an inference.
   - **Say why it matters, in three short sentences at most.** If it won't fit, keep what matters most to the company instead of packing it in. Name the real things this finding reached and what they do. For SSRF, list a few of the internal services or endpoints you hit and what each one is for. For account takeover, say how they get in, such as using the stolen login token to start their own session.
   - **Same root cause, another way in: call it an alternate path.** Start that bullet with "Alternate path:" and say what's different about it, such as extra clicks. Don't write it up as a separate impact.
   - **Cut the gobbledygook.** No token lengths, field names, status codes, retelling of the chain, or test notes such as "worked on all three test accounts". Keep a number only when it shows how big this is, such as "12,000 customer records".
   - **Say what was proven, not what might happen.** Skip generic lines like "could lead to reputational damage". Lead with the strongest supported escalated impact, not the base finding: if the SSRF read customer data, open with the data, not with reaching the server. Mark an inference as an inference; never present an untested chain as demonstrated.
   - **Everything else goes where triage will use it:** browser, account type, and other conditions in Prerequisites; timing, and how far that step was tested, in the step itself; IDs, token details, and scopes in the PoC output; the case for a higher rating in one line under Severity; what you tried that didn't work in `EVIDENCE.md`. When you rewrite an existing Impact, move these first, then cut them, so no proof is lost.
   - **Keep a limit in Impact only when it changes how bad the bug is,** in one sentence. If it's about one impact, put it in that bullet; if it's about the whole finding, make it the last bullet. The same goes for something you saw but didn't try, such as a shutdown control: say it wasn't tried, and keep it at the end with the limits. Never cut one if that makes the claim sound bigger than what was proven.
8. **Make evidence accessible**: Back every claim with the decisive request/response excerpt, observation, or screenshot in the report, plus any control the claim needs. Do not paste full raw logs. When GREEN, a triager can understand and reproduce the report without the researcher's lab or local files. If an attachment is needed, identify it by the exact attached filename and explain what it proves. Do not rely on local file paths, private lab URLs, or unexplained references unavailable to the triager; local artifacts alone are not evidence for the recipient.
9. **Paste test before delivery**: Read the entire report file as if selecting all and pasting it into the submission form. Remove template brackets, drafting instructions, internal caveat blocks, status labels, analyst commentary, local file references, escaped Markdown syntax, HTML tags or `<details>` blocks, HTML spacing entities, and any outer code fence around the report. Keep only submission content and code fences needed for commands, requests, responses, or logs.
10. **Source-fidelity and privacy test before delivery**: Compare the complete supplied source and validation evidence with the finished report and approved attachments, not merely the excerpts you chose to quote. Confirm every material safe proof value and negative control is present exactly; account for restricted values privately without copying them into the report. Scan the entire output for live credentials, including quoted request/response evidence and attachment content. If the claim depends on a value that cannot safely be disclosed or restated from authorized secret-free evidence, stop and name the gap under Source Fidelity.
11. **Independent report**: Prove every claim from this FID's own packet, and keep every other report and FID out of the file: no cross-report comparison, no reference to another report's validation or invalidation, and no "not re-run here" note (One report, one independent finding).

### Knowledge-Assumption Audit

Before delivery, read only the submission file as a capable triager unfamiliar with the target and the reporter's lab. Block delivery if any answer is no:

- From the Summary alone, can the reader say what the bug is, how it happens (at the level the evidence supports), and what the attacker gets?
- Does the report use only the five template sections (plus Program-required details when the program asks for them)?
- Can the reader obtain every required product-specific value from the report?
- Can the reader create every custom listener or service without inventing code or configuration?
- Is the required role, feature location, and network placement clear without product research?
- Does each decisive action have an adjacent success signal in a response, log, or state check?
- Is every proof section a numbered list, manual and automated alike, that the reader can follow without digging an action out of a paragraph?
- Can the reader distinguish fixed evidence values from values they must replace?
- Does the report give triage what they need to reproduce and fix it, and no more: duplicated explanation removed, every non-obvious operational detail kept?
- Does each Impact bullet say what the attacker gets rather than what they did, name the real things, and make sense to someone outside security (Rule 7)?
- Does the report stand on this FID's own evidence, with no mention of another report, FID, or another report's validation?

If essential information is missing from the supplied evidence and cannot be established during authorized testing, do not invent it or pad the report with prose. Mark the report not ready and request the exact missing detail.

After the read-back, tell the user the absolute path, cited evidence-index IDs, and whether this run performed live testing; do not imply platform submission.

---

## PUT IT ON THE BOARD

The operator reads reports and runs PoCs from Bounty Board, which shows what's in the finding's folder. There's nothing to upload: a file in that folder is on the Board, and a file anywhere else isn't. This is an explicit operator requirement. Do it every time you write or change a report or its PoC, whether or not the Board is running:

1. **Put the files in the packet.** Copy in the finished PoC and anything else the report tells the reader to use. Real files, not links, and not a path in scratch or `/tmp`. If you keep working on the PoC somewhere else, copy it in again each time it changes. Copying a finished PoC in doesn't count as changing it.
2. **Register the final report and check it.** With BBH, run this, and run it again after any later change:

   ```bash
   bbh agents/finding_report.py <program> <FID> --lane <lane> --report <resolved-packet>/<target-domain>-<vuln-type>-<FID>.md
   ```

   It asks a running Board what it shows. Fix whatever it lists under `problems` and run it again: exit 3 means the report is registered but the reader would be missing something. If a coordinator registers your reports, do step 1 and hand them this command.
3. **Say what's there.** Give the operator the FID, the report's file name and the PoC's file name. If you're stopping at the starter, say that too, and what the final report still needs. The Board can't say why there's no final report.

## PHASE 6: TRIAGE DECISION

Present this summary to the user in chat whether a report was created or a RED/YELLOW gate stopped creation. Keep any internal assessment out of the submission report; when none was created, say `Report: not created` and identify the missing proof rather than implying a file exists:

```
TRIAGE DECISION
═══════════════
Attacker path:     [LINK / DM / STORED / DIRECT REQUEST, N clicks - what the victim opens, or what the attacker sends]
  Victim:          [whose account, and the role it needs]
  Starts with:     [the account, seat or access the attacker needs first]
Attacker gets:     [SCRIPT IN THEIR TAB / SESSION / TOKEN / OWN ACCOUNT / DATA / SERVER - what it is, in plain words]
  IDs:             [where the attacker gets the IDs]
  Next step:       [how that turns into the end goal]
  Blocked by:      [captcha, password, 2FA - and the way round it]
End goal:          [account takeover, data leak, ... - what's proven, and what isn't]
Controls bypassed: [first → second, or none]
Difficulty:        [EASY / MEDIUM / HARD - why]
Duplicate risk:    [HIGH / MEDIUM / LOW / UNKNOWN - why, with source/date for any numbers]

Severity:    [Original] → [Escalated]
CVSS:        X.X - CVSS:3.1/AV:X/AC:X/PR:X/UI:X/S:X/C:X/I:X/A:X
Tested:      [NO - report-only source review / YES or PARTIAL - only under separate live authorization]
Validation:  [CONFIRMED / PARTIALLY CONFIRMED / UNVERIFIED / NOT REPRODUCIBLE]
Confidence:  [HIGH / MEDIUM / LOW]
Submission:  [GREEN / YELLOW / RED]
Action:      [REVIEW CANDIDATE / STRENGTHEN / DO NOT SUBMIT]
Bounty Est:  [$range]
Report:      <resolved-packet>/<target-domain>-<vuln-type>-<FID>.md (only if created)
```

**The exploit lines, Attacker path to Difficulty.** These are chat-only, and they come first because they answer what the operator asks first: how does this hit someone, what do we walk away with, and can we finish the job with it? Keep each to one short line. They're flexible: leave out a line that doesn't fit this bug, and add one if the bug needs it.

- **Attacker path:** how it gets to the victim or the server, then the clicks. Count from when the victim receives it, so opening the link is click 1. If nobody has to do anything (IDOR, SSRF, RCE), leave out `Victim` and the clicks. `Starts with` is for any bug where the attacker needs something first, such as a read-only seat in the same company.
- **Attacker gets:** what they're actually holding, starting with the kind, so it's clear whether they can log in. If they end up with two things, lead with the one that matters most and give the other its own line:
  - `SCRIPT IN THEIR TAB`: acts as the victim, and it's gone when the tab closes. It isn't a session. Only say the cookies or token were taken if this packet shows it.
  - `SESSION` or `TOKEN`: whose it is, what it opens, and how long it lasts if you know.
  - `OWN ACCOUNT`: a new login that belongs to the attacker, and its role.
  - `DATA`: whose, and whether they can read, change or delete it. For an IDOR, say in `IDs` where the attacker gets the IDs.
  - `SERVER`: code runs there, and what it can reach from there.
  - Something else, such as changing a setting on someone's account? Say it in your own words.
- **Next step** and **Blocked by:** how someone holding that gets to the end goal by hand, and what's in the way. Say who has to pass a captcha. In the attacker's own browser they solve it like anyone else. Script already running in the page can often get a token from an invisible one (reCAPTCHA v3) by asking the page's own widget, so don't call that a blocker until it's been tried. If neither works, name the way round it or say there isn't one yet. Leave `Blocked by` out when nothing is in the way.
- **End goal:** where it ends up, such as account takeover, company takeover or a data leak. Say which parts are proven, inferred or untested, and never imply an untested link was confirmed. If a link is still missing, name the goal, then write `Not established` and name the missing link, even when the severity is High or Critical.
- **Controls bypassed:** only protections that were meant to stop us and didn't, in the order we got past them, such as `CSP → HTML sanitizer`. A check that was never there isn't a bypass, so `none` is a fine answer.
- **Difficulty:** `EASY` is what a scanner or the first few tries would find. `MEDIUM` took one real trick or some digging. `HARD` took several: an odd spot, a bypass we had to work out, or things we had to know first. Then say why: was it in the usual spot, or somewhere most people don't look? Is the trick on public lists? What did we have to know first, such as an earlier finding, a special account, or the app's code? Leave out how many hours it took and what broke along the way.

In report-only mode fill these in from recorded evidence; do not contact the target or run a PoC for them. The finding's `Attacker gets` and `Attacker needs` text in the ledger often has them already, but check it against this packet. The reproduction steps stay in the report. If you're a worker, send the whole table back to the coordinator, and the coordinator shows it to the operator as it is.

Two filled in, both made up:

```
Attacker path:     STORED, 1 click - project name; the admin opens the archive list
  Victim:          workspace Admin
  Starts with:     a free account invited to one project
Attacker gets:     SCRIPT IN THEIR TAB - acts as the Admin until the tab closes
  Next step:       the script invites the attacker as Admin, they accept from their own inbox
  Blocked by:      nothing; the invite asks for no password
End goal:          workspace takeover - invite proven, accepting it untested
Controls bypassed: HTML sanitizer → CSP
Difficulty:        HARD - only the archive list skips the encoder, and the CSP bypass came from reading the app's code
Duplicate risk:    LOW - odd spot, two controls, private program with 40 hunters (2026-12-01)
```

```
Attacker path:     DIRECT REQUEST
  Starts with:     a read-only seat in the same company
Attacker gets:     DATA - every invoice in the company: read and delete
  IDs:             they count up by one
End goal:          data leak and tampering, proven; no account takeover
Controls bypassed: none, the check is missing
Difficulty:        EASY - standard read-only user test
Duplicate risk:    HIGH - easy to find, 12 known access issues on this target (2026-12-01)
```

**Duplicate risk.** Assess duplicate risk separately from whether the vulnerability is proven. If the program is known, consult `duplicate-intelligence.md` in its canonical scope directory when present; `pullscope` owns that directory (default `~/Shared/scopes/<program>/`). Resolve the directory from the saved scope, not a literal owner/handle string (`owner/demo` uses `demo`). Use supplied or already-local target/category known-issue counts, disclosed reports, program duplicate-grouping rules, and confirmed local outcomes with source and observation date. Compare root cause and affected functionality, not just vulnerability labels or hostnames; do not attribute wildcard or program totals to a specific subdomain. Missing, stale, unmatched, or inadequate numbers count as UNKNOWN, not LOW. With no numbers for this class, only a program total or nothing at all, let the difficulty decide and say that's what you used: a HARD bug in an unusual spot on a private program with few hunters can be LOW, and an EASY one on a busy program is probably HIGH. The hard part only counts when it's in the bug or needed to reach it; a hard chain after an easy bug doesn't, because triage matches the root cause. Preserve the meaning and confidence of each count: label an inferred accepted-versus-submission mapping as inferred, and never treat total submissions minus accepted as the duplicate count because submissions can have other outcomes. A high aggregate count is not a calculated probability or proof of a duplicate; label a platform-confirmed duplicate explicitly. Keep this assessment in chat, not in the paste-ready report; in report-only mode do not contact the target or fetch a platform/API for this assessment. Comparison is duplicate analysis, not shared validation: a related report is a separate FID, so keep its validation out of this report and re-run any shared chain for this FID before claiming it.

If RED: explain what's wrong and what would fix it.
If YELLOW: explain what's borderline and whether escalation helped.
If GREEN: say the report is a candidate for review, not that a platform submission occurred.

## Related skills

- If you write or change any PoC, inline `curl` included, load `triager-first-poc-authoring` and `poc-tooling-policy` first.
- If a separately authorized live test needs owned accounts or a browser, load `email-access-policy` for the identity, `mail` for its verification messages, and `chromium-test` for the provisioned browser.
- If the FID, packet, or proof pointers cannot be resolved from the ledger, load `ledger`.
- If the operator supplies duplicate, known-issue, or disclosure observations to record, load `pullscope`.
- If Phase 4 finds an untested escalation that could change severity, return it to the finding owner for `impact-escalation` (XSS: `xss-escalation`); do not test it from this skill.
