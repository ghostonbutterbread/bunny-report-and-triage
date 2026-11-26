"""Static contract checks for the minimal upstream fork."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SkillContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_followup_route_keeps_style_proof_and_boundaries(self):
        description = self.skill.split("description:", 1)[1].split("\n", 1)[0]
        self.assertIn("follow-ups", description)
        self.assertIn("reports", description)
        self.assertIn("comments", description)
        reply = self.skill.split("## Follow-ups and program comments", 1)[1].split("## Full report workflow", 1)[0]
        for phrase in (
            "actual question", "read the relevant exchange", "identify missing context",
            "Before delivery, reread the reply", "whether it is a draft or was actually posted",
            "my report", "this report", "not by its report ID",
            "one source line", "no em dashes", "Preserve literal shareable", "mask sensitive fields",
            "only when it helps", "decisive observed result", "hosted artifact",
            "recipient access", "Do not publish or host without authorization", "Never expose live credentials",
            "triager-first-poc-authoring", "does not authorize live testing or external submission",
            "not automatically to a follow-up",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, reply)
        self.assertIn("## Submission package", self.skill)
        self.assertIn("PHASE 1: INTAKE", self.skill)

    def test_report_style_and_xss_attribution(self):
        audience = self.skill.split("## REPORT AUDIENCE AND INFORMATION DENSITY", 1)[1].split("$ARGUMENTS", 1)[0]
        self.assertIn("Do not narrate ownership or authorization", audience)
        self.assertIn("victims, roles, and relationships", audience)
        readiness = self.skill.split("## PHASE 3: SUBMISSION READINESS", 1)[1].split("## PHASE 4:", 1)[0]
        xss = readiness.split("### XSS\n", 1)[1].split("### ", 1)[0]
        for phrase in ("recorded vulnerable path", "observed result", "Developer tools", "JavaScript run independently in the console does not prove XSS or an XSS-driven effect", "finding owner for revalidation", "do not claim the effect was verified"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, xss)

    def test_identity_and_license(self):
        self.assertTrue(self.skill.startswith("---\nname: bunny-report-and-triage\n"))
        self.assertIn("Copyright (c) 2026 Sequester-AG", (ROOT / "LICENSE").read_text())

    def test_upstream_intake_and_six_phase_method(self):
        for phrase in (
            "Require an exact, real ledger-linked finding packet and source path",
            "Extract from the selected FID packet source",
            "PHASE 1: INTAKE", "PHASE 2: LIVE END-TO-END TESTING",
            "PHASE 3: SUBMISSION READINESS", "PHASE 4: ESCALATION",
            "PHASE 5: GENERATE SUBMISSION REPORT", "PHASE 6: TRIAGE DECISION",
            "Skip Phase 2 entirely in report-only mode",
            "separate assignment must explicitly authorize live testing",
            "If the PoC fails:", "STOP before creating the FID-named output",
            "Decisive cited prior proof", "reason about the maximum defensible impact",
            "do not test a chain live", "Knowledge-Assumption Audit",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill)
        self.assertNotIn("do not use an existing report", self.skill)
        self.assertNotIn("trial draft", self.skill.lower())

    def test_upstream_report_and_decision_gates(self):
        for phrase in (
            "### Summary", "### Steps to reproduce", "### Impact", "### Remediation",
            "Paste test before delivery", "Source-fidelity and privacy test before delivery",
            "Preserve material shareable evidence", "CVSS:        X.X",
            "Bounty Est:  [$range]", "If GREEN: say the report is a candidate for review",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill)

    def test_triage_decision_includes_evidence_qualified_practical_path(self):
        phase = self.skill.split("## PHASE 6: TRIAGE DECISION", 1)[1].split("## RULES", 1)[0]
        template = phase.split("```\nTRIAGE DECISION\n", 1)[1].split("\n```", 1)[0]
        self.assertLess(template.index("Action:"), template.index("Practical Exploitation Path:"))
        self.assertLess(template.index("Practical Exploitation Path:"), template.index("Report:"))
        for phrase in (
            "attacker prerequisite", "victim interaction", "user or server impact",
            "proven", "inferred", "untested", "Not established", "missing link",
            "report-only", "chat-only",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, phase)

    def test_duplicate_intelligence_is_local_optional_and_chat_only(self):
        phase = self.skill.split("## PHASE 6: TRIAGE DECISION", 1)[1].split("## RULES", 1)[0]
        for phrase in (
            "duplicate-intelligence.md", "Duplicate risk:", "UNKNOWN", "not LOW",
            "source and observation date", "root cause", "not a calculated probability",
            "chat, not in the paste-ready report", "do not contact the target",
            "already-local", "owner/demo", "fetch a platform/API",
            "label an inferred accepted-versus-submission mapping as inferred",
            "never treat total submissions minus accepted as the duplicate count",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, phase)

    def test_only_local_mail_and_chromium_interfaces(self):
        for phrase in ("email-access-policy", "**mail**", "**chromium-test**", "provisioned Chromium browser"):
            self.assertIn(phrase, self.skill)
        for obsolete in ("agent-email", "agent-browser", "in-app browser"):
            self.assertNotIn(obsolete, self.skill)
        for role in ("IDOR/BOLA", "Privilege escalation", "Access control", "Auth bugs"):
            self.assertIn(role, self.skill)

    def test_report_and_optional_poc_in_ledger_packet(self):
        path = "<resolved-packet>/<target-domain>-<vuln-type>-<FID>.md"
        self.assertIn(path, self.skill)
        self.assertIn("stored `report_dir`", self.skill)
        self.assertIn("choose the smallest reviewer-facing PoC", self.skill)
        self.assertIn("alongside the report in the ledger-resolved finding packet", self.skill)
        self.assertIn("Optional screenshots and supporting artifacts belong in `evidence/`", self.readme)
        self.assertNotIn("_meta/", self.skill)
        self.assertIn("Existing `REPORT.md` or `SUBMISSION.md`", self.skill)
        self.assertNotIn("alongside the report under `reports/<FID>/`", self.skill)

    def test_simple_replay_prefers_inline_curl_without_duplicate_manual_section(self):
        for phrase in (
            "#### Proof of Concept", "including a single ID",
            "omit the Manual Reproduction heading", "browser-to-shell harvest",
            "when a safe browser read is available", "otherwise give the exact alternative source",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.skill, f"Missing: {phrase}")

    def test_dependent_setup_requires_standalone_guided_poc_and_manual_replay(self):
        for phrase in (
            "triager-first-poc-authoring", "poc.<ext>",
            "discover target-specific IDs", "send the dependent requests",
            "verify the claimed effect", "#### Manual Reproduction", "inline browser JavaScript",
            "only required flags", "same finding and observed effect",
            "supports `--proxy URL`", "Cookie header for a session-based target",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.skill, f"Missing: {phrase}")
        self.assertIn("ledger-resolved FID packet destination", self.skill)

    def test_reviewer_runtime_inputs_do_not_embed_reporter_session(self):
        for phrase in (
            "reviewer-run input exception", "reviewer's Cookie header",
            "reporter's live session Cookie", "reviewer-owned fixture IDs",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.skill, f"Missing: {phrase}")

    def test_source_fidelity_checks_all_material_proof_and_stops_for_secrets(self):
        for phrase in (
            "including negative controls", "not merely the excerpts you chose to quote",
            "stop before placing the restricted original in the paste-ready report",
            "otherwise obtain an authorized secret-free observation",
            "Scan the entire output for live credentials",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.skill, f"Missing: {phrase}")

    def test_private_evidence_and_red_gate_do_not_authorize_leaks(self):
        for phrase in (
            "never in BBH `EVIDENCE.md`", "outside shared report packets",
            "approved private evidence location", "never authorizes copying a live credential",
            "symlinks in intermediate directories and leaf files",
            "Report: not created", "whether a report was created",
            "<lane-root>/ledgers/ledger.json", "context/target_profile.json",
            "unapproved** private response content", "specifically approves that excerpt",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.skill.lower())
        self.assertNotIn("unless the user explicitly authorizes a specific redaction", self.skill)
        self.assertNotIn("ask for an explicit disclosure/redaction decision", self.skill)
        self.assertNotIn("After writing the report, present this summary", self.skill)

    def test_non_cookie_auth_is_provided_at_runtime_for_guided_poc(self):
        for phrase in (
            "Bearer token or API key when the target uses one",
            "rather than embedding the reporter's credential",
        ):
            self.assertTrue(phrase in self.skill, f"Missing: {phrase}")

    def test_readiness_checks_final_reviewer_artifact(self):
        for phrase in (
            "inspect the finished PoC's setup, requests, output, and failure paths",
            "Do not execute it in report-only mode",
        ):
            self.assertTrue(phrase in self.skill, f"Missing: {phrase}")

    def test_delegates_poc_authoring_and_requires_final_e2e_run(self):
        for phrase in (
            "Every PoC you create or revise MUST load `triager-first-poc-authoring` and `poc-tooling-policy` first",
            "even a fixed request with no reviewer-specific values",
            "separate `poc.<ext>`", "authorized final-artifact effect verification",
            "not ready", "JSON Cookie", "If the required authoring skill is unavailable",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.skill, f"Missing: {phrase}")
        self.assertNotIn("does not need it", self.skill)
        self.assertNotIn("for a standalone PoC, `triager-first-poc-authoring`", self.skill)
        self.assertNotIn("change a standalone PoC, follow", self.skill)
        self.assertIn("author or change any PoC (standalone, browser JavaScript, inline `curl`, or manual replay)", self.skill)
        self.assertIn("Copying a recorded request into the report", self.skill)
        self.assertIn("the recorded run satisfies the readiness gate for that copy", self.skill)
        self.assertIn("That faithful copy is allowed in report-only mode", self.skill)
        self.assertIn("A new value-harvest snippet is not covered by the recorded run", self.skill)
        self.assertNotIn("neither authors nor executes a PoC", self.readme)
        rules = self.skill.split("### Report Rules", 1)[1].split("### Knowledge-Assumption Audit", 1)[0]
        self.assertIn("In report-only mode, a faithful copy of a recorded request", rules)
        self.assertIn("be marked unverified with the package kept YELLOW", rules)
        package = self.skill.split("## Submission package", 1)[1].split("## Editing an existing report", 1)[0]
        self.assertIn("Any PoC in the package, including an inline `curl`", package)
        reply = self.skill.split("## Follow-ups and program comments", 1)[1].split("## Full report workflow", 1)[0]
        self.assertIn("including a short `curl`, MUST load `triager-first-poc-authoring`", reply)
        self.assertIn("from a standalone script to a fixed inline `curl`, requires `triager-first-poc-authoring`", self.readme)

    def test_submission_format_has_bullet_prerequisites_and_command_flag_bullets(self):
        report_template = self.skill.split("### Report Template", 1)[1].split("### Report Rules", 1)[0]
        self.assertIn("**Prerequisites**\n- ", report_template)
        self.assertIn("```bash\npython3 poc.py\n```", report_template)
        self.assertIn("- `--proxy URL`", report_template)
        self.assertIn("implemented flags", report_template)
        self.assertIn("one command line", report_template)
        self.assertIn("#### Manual Reproduction", report_template)
        self.assertIn('as seen in PoC step 3', report_template)
        self.assertIn("do not retell the PoC", report_template)
        self.assertIn("If the sentence still states the impact after that pointer is removed", self.skill)
        self.assertIn("This citation limit is the Impact section only", self.skill)
        self.assertNotIn("state the proof for each step", self.skill)

    def test_report_and_triage_output_use_hyphens_not_em_dashes(self):
        report_template = self.skill.split("````text\n", 1)[1].split("\n````", 1)[0]
        decision_template = self.skill.split("```\nTRIAGE DECISION\n", 1)[1].split("\n```", 1)[0]
        self.assertNotIn("—", report_template)
        self.assertNotIn("—", decision_template)
        self.assertIn("use ` - ` instead", self.skill)
        self.assertIn("literal commands, payloads, URLs, or quoted evidence", self.skill)
        self.assertIn("no em dashes", self.readme)

    def test_readme_matches_fork_interfaces(self):
        self.assertIn("$bunny-report-and-triage", self.readme)
        self.assertIn("reports/D15-api-idor/example-com-idor-D15.md", self.readme)
        self.assertIn("`mail`", self.readme)
        self.assertIn("`chromium-test`", self.readme)
        self.assertNotIn("agent-email-cli", self.readme)
        self.assertNotIn("agent-browser", self.readme)

    def test_evidence_first_ledger_source(self):
        for phrase in (
            "ledger-resolved finding packet", "linked ledger context/proof",
            "`## Claim and status`", "`Verified: ...`", "`## Evidence index`",
            "exact, resolvable pointers", "independent effect verification",
            "A `Pending` field", "stop before report creation",
            "For legacy `REPORT.md` or `SUBMISSION.md` intake",
            "do not infer evidence from neighboring findings",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.skill.lower())
        self.assertIn("Neither file is required or created for new findings", self.readme)

    def test_historical_fid_only_packet_is_explicit_fallback(self):
        self.assertIn("or a legacy `reports/<FID>/` packet", self.skill)
        self.assertIn("when the stored path is absent", self.skill)
        self.assertIn("verify that `evidence_path` is in that same packet", self.skill)
        self.assertNotIn("Write exactly one new file at `reports/<FID>/", self.skill)

    def test_exact_fid_report_only_no_canonical_output_or_overwrite(self):
        for phrase in (
            "FID verbatim from the canonical ledger", "exact ledger FID",
            "<resolved-packet>/<target-domain>-<vuln-type>-<FID>.md",
            "every path component", "Do not traverse another FID",
            "create exclusively", "never overwrite or append a timestamp/version suffix",
            "Do not create or edit `EVIDENCE.md`, `REPORT.md`, `SUBMISSION.md`",
            "Read back the new report", "Do not contact a target, run a PoC",
            "Tested:      [NO - report-only source review",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), self.skill.lower())


    def test_one_line_paragraph_contract(self):
        self.assertIn("Keep paragraphs 1 line, don't manually create the line breaks.", self.skill)
        self.assertIn("Preserve necessary line breaks in code, requests, responses, and other literal evidence.", self.skill)

    def test_report_prose_is_colloquial_but_precise(self):
        audience = self.skill.split("## REPORT AUDIENCE AND INFORMATION DENSITY", 1)[1].split("## PHASE 1: INTAKE", 1)[0]
        self.assertIn("Write colloquially", audience)
        self.assertIn("plain, direct sentences", audience)
        self.assertIn("every technical claim precise", audience)

    def test_template_opens_with_what_why_impact_in_five_sections(self):
        template = self.skill.split("````text\n", 1)[1].split("\n````", 1)[0]
        headings = [line for line in template.splitlines() if line.startswith("### ")]
        self.assertEqual(
            headings,
            ["### Summary", "### Why it exists", "### Steps to reproduce", "### Impact", "### Remediation"],
        )
        summary = template.split("### Summary", 1)[1].split("### Why it exists", 1)[0]
        order = [summary.index(p) for p in ("what the vulnerability is", "why it exists", "what it means for the company")]
        self.assertEqual(order, sorted(order))
        self.assertNotIn("Lead with impact", summary)
        self.assertIn("root cause", template.split("### Why it exists", 1)[1].split("### Steps to reproduce", 1)[0])
        section = self.skill.split("### Report Template", 1)[1].split("### Report Rules", 1)[0]
        self.assertIn("Use only these five sections", section)
        self.assertIn("### Program-required details", section)
        self.assertIn("**Root cause**", self.skill.split("## PHASE 1: INTAKE", 1)[1].split("## SOURCE FIDELITY", 1)[0])
        audit = self.skill.split("### Knowledge-Assumption Audit", 1)[1].split("## PHASE 6", 1)[0]
        self.assertIn("From the Summary alone", audit)
        self.assertIn("only the five template sections", audit)
        self.assertNotIn("Lead with the worst-case proven impact", self.skill)
        self.assertNotIn("bounds to their own sections", summary)
        self.assertIn("a material limit on the claim may take one clause", summary)
        self.assertIn("never invent source details", template)
        self.assertIn("Proof values and negative controls stay in the report (Rule 12)", section)
        self.assertIn("proof values and negative controls stay in the report under Rule 12", self.skill)
        self.assertIn("In Steps to reproduce, use short numbered steps", self.skill)
        self.assertIn("Front-load what the bug is, why it exists, and its impact", self.skill)
        self.assertIn("five sections", self.readme)

    def test_edits_route_through_skill_and_keep_template(self):
        description = self.skill.split("description:", 1)[1].split("\n", 1)[0]
        self.assertIn("edit", description)
        self.assertLessEqual(len(description.strip().strip('"')), 60)
        edit = self.skill.split("## Editing an existing report", 1)[1].split("Your goals:", 1)[0]
        for phrase in (
            "Load this skill before changing any submission report",
            "legacy `SUBMISSION.md` or `REPORT.md`",
            "a report named in the current request", "Do not restructure other reports you come across",
            "Triager feedback on a submitted report is answered under Follow-ups",
            "Phase 5 ledger, path-component, and symlink checks", "edit the requested file in place",
            "current Report Template and Report Rules",
            "keep every proof value, negative control, and reproduction step",
            "drop other material only when `EVIDENCE.md` or linked proof already holds it",
            "_archive/<report-name>.pre-rewrite-<UTC timestamp>.md",
            "exclusively (`O_EXCL`) and read it back", "already submitted",
            "does not authorize live testing",
            "on the whole edited file",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase.lower(), edit.lower())
        phase5 = self.skill.split("## PHASE 5", 1)[1].split("### Report Template", 1)[0]
        self.assertIn("When writing a new report, do not create or edit", phase5)
        self.assertIn("changing an existing report follows Editing an existing report", phase5)
        self.assertIn("To edit an existing report, load the skill first", self.readme)


if __name__ == "__main__":
    unittest.main()
