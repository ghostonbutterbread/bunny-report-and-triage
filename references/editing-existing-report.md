# Editing an existing report

Load this before changing any submission report: the packet's `<target-domain>-<vuln-type>-<FID>.md`, or a legacy `SUBMISSION.md` or `REPORT.md` that is still the packet's main report. Load `bunny-report-and-triage` first, then this reference; it expands the skill's edit mode and does not replace it. The skill's template, Report Rules, PoC rules, Source Fidelity, and One report, one independent finding still apply.

## Scope

- This covers a report named in the current request (from the operator or a coordinator, including an impact or severity update) and a report you are delivering in this task. Do not restructure other reports you come across.
- A request to improve or compare a report's PoC, wording, or evidence that changes report text is a report edit and uses this reference; a PoC change also loads the PoC skills in the same package.
- Editing keeps the report independent. Prove every changed or kept claim from this FID's own `EVIDENCE.md` and linked proof; never cite another report or FID, another report's validation status, or a "not re-run here" note. Remove any such reference you find while editing the whole file. If the edit needs a downstream chain that was only validated in another report, either re-run it for this FID under separate live authorization and record the run, or keep the claim to what this FID's own evidence proves.
- Triager feedback on a submitted report is answered under Follow-ups (`references/triage-replies.md`); edit the report file only when a revised report is requested.

## Steps

1. Resolve the packet, the file, and any `_archive/` directory with the Phase 5 ledger, path-component, and symlink checks, then edit the requested file in place. The Phase 5 create-only rule is for new reports; an edit does not create a second report or a renamed copy.
2. Before a restructure, a rewrite, or any change to a report that was already submitted, create `_archive/<report-name>.pre-rewrite-<UTC timestamp>.md` in the same packet exclusively (`O_EXCL`) and read it back before changing the report. A small in-place correction to an unsubmitted report needs no copy.
3. Leave the whole report in the current Report Template and Report Rules. If it predates them, restructure it while making the requested change. Keep every proof value, negative control, and reproduction step it already had; drop other material only when `EVIDENCE.md` or linked proof already holds it, otherwise keep it in the section it supports.
4. Trace every new or changed claim to `EVIDENCE.md` or linked proof, as in Phase 1. Proof from another report is not this FID's proof: do not import it, and do not let an edit upgrade the claim beyond this FID's own evidence. An edit does not turn an unverified effect into a demonstrated one, and it does not authorize live testing. A PoC change follows `triager-first-poc-authoring` and `poc-tooling-policy` under `SKILL.md` PoC rules. When the edit reframes an existing finding around a newly proven higher impact, load `impact-reframe` first: it runs the PoC revision and the report reframe together while keeping this skill's rules, including pruning stale PoC steps and updating cleanup.
5. Before delivery, run the paste test, the source-fidelity and privacy test, and the Knowledge-Assumption Audit (including its independent-report check) on the whole edited file, not only the changed lines. Tell the user the path and what changed.
