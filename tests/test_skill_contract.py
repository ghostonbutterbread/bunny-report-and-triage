"""Static contract checks for the minimal upstream fork."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SkillContract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.skill = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")
        cls.refs = {
            path.name: path.read_text(encoding="utf-8")
            for path in sorted((ROOT / "references").glob("*.md"))
        }
        cls.replies = cls.refs["triage-replies.md"]
        cls.editing = cls.refs["editing-existing-report.md"]
        cls.live = cls.refs["live-validation.md"]
        cls.escalation = cls.refs["escalation-paths.md"]
        cls.poc = cls.skill.split("## POC RULES", 1)[1].split("## PHASE 3:", 1)[0]

    def test_followup_route_keeps_style_proof_and_boundaries(self):
        description = self.skill.split("description:", 1)[1].split("\n", 1)[0]
        self.assertIn("follow-ups", description)
        self.assertIn("reports", description)
        self.assertIn("comments", description)
        reply = self.replies
        for phrase in (
            "actual question", "Read the relevant exchange", "identify missing context",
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
        self.assertIn("load `references/triage-replies.md` before drafting", self.skill)
        self.assertIn("duplicate or N/A dispute, or retest request", self.skill)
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
            "STOP before creating the FID-named output",
            "Decisive cited prior proof", "reason about the maximum defensible impact",
            "do not test a chain live", "Knowledge-Assumption Audit",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill)
        self.assertIn("If the PoC fails:", self.live)
        self.assertIn("load `references/live-validation.md` before testing", self.skill)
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

    def test_triage_decision_opens_with_how_the_bug_is_used(self):
        phase = self.skill.split("## PHASE 6: TRIAGE DECISION", 1)[1].split("## Related skills", 1)[0]
        template = phase.split("```\nTRIAGE DECISION\n", 1)[1].split("\n```", 1)[0]
        order = ("Attacker path:", "Victim:", "Starts with:", "Attacker gets:", "IDs:", "Next step:", "Blocked by:",
                 "End goal:", "Controls bypassed:", "Difficulty:", "Duplicate risk:", "Severity:", "Action:", "Report:")
        places = [template.index(label) for label in order]
        self.assertEqual(places, sorted(places))
        self.assertNotIn("Practical Exploitation Path", self.skill)
        for phrase in (
            "opening the link is click 1", "If nobody has to do anything (IDOR, SSRF, RCE), leave out `Victim`",
            "leave out a line that doesn't fit this bug, and add one if the bug needs it",
            "`SCRIPT IN THEIR TAB`", "It isn't a session", "`OWN ACCOUNT`", "`DATA`", "`SERVER`",
            "Say who has to pass a captcha", "don't call that a blocker until it's been tried", "A check that was never there isn't a bypass",
            "proven, inferred or untested", "never imply an untested link was confirmed",
            "Not established", "missing link", "report-only", "chat-only",
            "the coordinator shows it to the operator as it is",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, phase)

    def test_duplicate_risk_uses_difficulty_when_there_are_no_numbers(self):
        phase = self.skill.split("## PHASE 6: TRIAGE DECISION", 1)[1].split("## Related skills", 1)[0]
        for phrase in (
            "let the difficulty decide and say that's what you used",
            "The hard part only counts when it's in the bug or needed to reach it",
            "Leave out how many hours it took",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, phase)

    def test_duplicate_intelligence_is_local_optional_and_chat_only(self):
        phase = self.skill.split("## PHASE 6: TRIAGE DECISION", 1)[1].split("## Related skills", 1)[0]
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
            self.assertIn(phrase, self.live)
        for text in (self.skill, *self.refs.values()):
            for obsolete in ("agent-email", "agent-browser", "in-app browser"):
                self.assertNotIn(obsolete, text)
        for role in ("IDOR/BOLA", "Privilege escalation", "Access control", "Auth bugs"):
            self.assertIn(role, self.live)
        for skill in ("email-access-policy", "`mail`", "`chromium-test`"):
            self.assertIn(skill, self.skill.split("## Related skills", 1)[1])

    def test_report_and_optional_poc_in_ledger_packet(self):
        path = "<resolved-packet>/<target-domain>-<vuln-type>-<FID>.md"
        self.assertIn(path, self.skill)
        self.assertIn("stored `report_dir`", self.skill)
        self.assertIn("choose the reviewer-facing format that reproduces the validated effect with the least reviewer setup", self.poc)
        self.assertNotIn("smallest", self.skill)
        self.assertIn("alongside the report in the ledger-resolved finding packet", self.skill)
        self.assertIn("Optional screenshots and supporting artifacts belong in `evidence/`", self.readme)
        self.assertNotIn("_meta/", self.skill)
        self.assertIn("Existing `REPORT.md` or `SUBMISSION.md`", self.skill)
        self.assertNotIn("alongside the report under `reports/<FID>/`", self.skill)

    def test_payload_proof_first_and_proof_sections_named_by_claim(self):
        for phrase in (
            "#### Manual Reproduction", "#### Proof of Concept",
            "Payload proof first", "do not create a script",
            "Scripts prove only the steps the payload cannot",
            "Name each proof section by what it proves",
            "Python is always attached as `poc.py` and never pasted into the report",
            "including a single ID", "browser-to-shell harvest",
            "when a safe browser read is available", "otherwise give the exact alternative source",
            "Do not paste full raw logs",
            "never put HTML tags such as `<details>` in the report",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.skill, f"Missing: {phrase}")

    def test_a_failed_proof_never_falls_back_to_a_console_snippet(self):
        self.assertIn("No console snippets to get the PoC going", self.poc)
        self.assertIn("as a check, a fallback, or a fix for a proof that didn't run", self.poc)
        self.assertIn("When they say it doesn't reproduce", self.replies)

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
            "reviewer-run input exception", "reviewer's cookie header",
            "reporter's live session cookie", "reviewer-owned fixture ids",
        ):
            with self.subTest(phrase=phrase):
                self.assertTrue(phrase in self.skill.lower(), f"Missing: {phrase}")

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
            "Inspect the finished PoC's setup, requests, output, and failure paths",
            "Do not execute it in report-only mode",
        ):
            self.assertTrue(phrase in self.poc, f"Missing: {phrase}")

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
        self.assertIn("That faithful copy is allowed in report-only mode", self.poc)
        self.assertIn("marked unverified with the package kept YELLOW", self.poc)
        required = self.skill.split("## Required on every new report", 1)[1].split("## Report-only boundary", 1)[0]
        self.assertIn("any PoC, inline `curl` included, load `triager-first-poc-authoring` and `poc-tooling-policy`", required)
        self.assertIn("including a short `curl`, MUST load `triager-first-poc-authoring`", self.replies)
        self.assertIn("from a standalone script to a fixed inline `curl`, requires `triager-first-poc-authoring`", self.readme)

    def test_submission_format_has_bullet_prerequisites_and_command_flag_bullets(self):
        report_template = self.skill.split("### Report Template", 1)[1].split("### Report Rules", 1)[0]
        self.assertIn("**Prerequisites**\n- ", report_template)
        self.assertIn("   ```bash\n   python3 poc.py\n   ```", report_template)
        self.assertIn("- `--proxy URL`", report_template)
        self.assertIn("implemented flags", report_template)
        self.assertIn("one command line", report_template)
        self.assertIn("#### Manual Reproduction - ", report_template)
        self.assertIn("#### Proof of Concept - ", report_template)
        self.assertLess(report_template.index("#### Manual Reproduction"), report_template.index("#### Proof of Concept"))
        impact = report_template.split("### Impact", 1)[1].split("### Remediation", 1)[0]
        for phrase in ("worst first, one proven impact per bullet", "in your own words", "naming the real things", "An action such as a script running is not an impact", "Alternate path:", "do not retell the PoC"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, impact)
        self.assertNotIn("Regulatory/compliance", impact)
        self.assertIn("every impact this FID proved, worst first, one per bullet", self.skill)
        self.assertIn("list a few of the internal services or endpoints you hit and what each one is for", self.skill)
        self.assertIn("Say what was proven, not what might happen", self.skill)
        self.assertIn("three short sentences at most", self.skill)
        self.assertIn("Write the consequence, not the action", self.skill)
        self.assertIn('test notes such as "worked on all three test accounts"', self.skill)
        self.assertNotIn('Start each bullet with "An attacker can', self.skill)
        self.assertIn("move these first, then cut them, so no proof is lost", self.skill)
        self.assertIn("Never cut one if that makes the claim sound bigger than what was proven", self.skill)
        self.assertNotIn("tie each escalation step to its proof", self.skill)
        self.assertNotIn("state the proof for each step", self.skill)

    def test_every_proof_section_is_numbered_steps(self):
        template = self.skill.split("````text\n", 1)[1].split("\n````", 1)[0]
        steps = template.split("### Steps to reproduce", 1)[1].split("### Impact", 1)[0]
        manual, automated = steps.split("#### Manual Reproduction - ", 1)[1].split("#### Proof of Concept - ", 1)
        for name, section in (("manual", manual), ("automated", automated)):
            with self.subTest(section=name):
                numbers = [line.split(".", 1)[0] for line in section.splitlines() if line[:1].isdigit()]
                self.assertGreaterEqual(len(numbers), 3)
                self.assertEqual(numbers, [str(i) for i in range(1, len(numbers) + 1)])
        self.assertIn("Numbered steps, manual or automated", self.poc)
        required = self.skill.split("## Required on every new report", 1)[1].split("## ONE REPORT", 1)[0]
        self.assertIn("as short numbered steps", required)
        self.assertNotIn("not a transcript of its workflow", self.skill)

    def test_proof_shows_most_impact_and_webhook_only_when_data_comes_back(self):
        for phrase in (
            "Show the path to the most impact", "Webhook when data has to come back",
            "only when nothing stronger is proven", "show the changed state instead", "Never put our own webhook URL in the report",
            "the reviewer's webhook URL in place of ours", "turning a recorded `alert` into a payload that takes over",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.poc)
        self.assertIn("their webhook URL, and reviewer-owned fixture IDs", self.skill)

    def test_simple_bugs_get_manual_steps_and_long_ones_get_a_poc_that_prints_its_steps(self):
        rule = self.poc.split("**Manual steps, a PoC, or both.**", 1)[1].split("- **Payload proof first.**", 1)[0]
        for phrase in (
            "in two or three steps, with just a browser or one `curl`", "LFI shows the file", "automate it in Proof of Concept",
            "leave Manual Reproduction out", "It prints each step as it runs", "`--proxy`",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, rule)
        template = self.skill.split("````text\n", 1)[1].split("\n````", 1)[0]
        self.assertIn("What do they need for this bug? One short line each, no explanations", template)
        self.assertIn("Leave this section out when it takes more than that", template)
        self.assertNotIn("Omit this section only when the proof is entirely automated", self.skill)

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
        self.assertIn("Three sentences, one each", summary)
        order = [summary.index(p) for p in ("what the bug is", "how it happens", "what the attacker gets")]
        self.assertEqual(order, sorted(order))
        self.assertNotIn("what it means for the company", summary)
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
        self.assertIn("Proof values and negative controls stay in the report (Source Fidelity)", section)
        audience = self.skill.split("## REPORT AUDIENCE AND INFORMATION DENSITY", 1)[1].split("$ARGUMENTS", 1)[0]
        self.assertIn("belongs in `EVIDENCE.md`", audience)
        self.assertIn("In Steps to reproduce, use short numbered steps", self.skill)
        rules = self.skill.split("### Report Rules", 1)[1].split("### Knowledge-Assumption Audit", 1)[0]
        self.assertIn("one each: what the bug is (and where), how it happens, and the impact (what the attacker gets)", rules)
        self.assertIn("what the bug is, how it happens", audit)
        self.assertIn("what the attacker gets", audit)
        self.assertIn("five sections", self.readme)

    def test_edits_route_through_skill_and_keep_template(self):
        description = self.skill.split("description:", 1)[1].split("\n", 1)[0]
        self.assertIn("edit", description)
        self.assertLessEqual(len(description.strip().strip('"')), 60)
        self.assertIn("load `references/editing-existing-report.md` before editing", self.skill)
        self.assertIn("including an impact or severity update", self.skill)
        edit = self.editing
        for phrase in (
            "Load this before changing any submission report",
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
        self.assertIn("changing an existing report follows `references/editing-existing-report.md`", phase5)
        self.assertIn("To edit an existing report, load the skill first", self.readme)

    def test_frontmatter_parses_with_discovery_budget(self):
        self.assertTrue(self.skill.startswith("---\n"))
        raw = self.skill.split("---\n", 2)[1]
        try:
            import yaml
        except ImportError:  # pragma: no cover - fallback when PyYAML is absent
            meta = dict(line.split(": ", 1) for line in raw.strip().splitlines())
            meta = {k: v.strip().strip('"') for k, v in meta.items()}
        else:
            meta = yaml.safe_load(raw)
        self.assertEqual(meta["name"], "bunny-report-and-triage")
        self.assertLessEqual(len(meta["description"]), 60)
        self.assertTrue(meta["description"].startswith("Use to write or edit reports"))
        for key in ("argument-hint", "allowed-tools"):
            self.assertIn(key, meta)

    def test_reference_links_resolve_and_each_has_a_load_trigger(self):
        import re
        link = re.compile(r"`(references/[a-z0-9._-]+\.md)`")
        linked = set()
        for name, text in (("SKILL.md", self.skill), *self.refs.items()):
            for target in link.findall(text):
                with self.subTest(source=name, target=target):
                    self.assertTrue((ROOT / target).is_file(), f"{name} links missing {target}")
                linked.add(target)
        for name in self.refs:
            target = f"references/{name}"
            with self.subTest(reference=target):
                trigger = [line for line in self.skill.splitlines() if target in line and "load" in line.lower()]
                self.assertTrue(trigger, f"SKILL.md has no load trigger for {target}")

    def test_no_machine_specific_paths(self):
        for name, text in (("SKILL.md", self.skill), ("README.md", self.readme), *self.refs.items()):
            for bad in ("/home/", "/Users/"):
                with self.subTest(file=name, path=bad):
                    self.assertNotIn(bad, text)

    def test_new_report_path_stays_in_skill(self):
        for phrase in (
            "````text\n", "### Report Rules", "### Knowledge-Assumption Audit", "## POC RULES",
            "## SOURCE FIDELITY", "### Reproduction-Completeness Gate", "### Auto-Reject",
            "Duplicate risk:", "Severity:    [Original]", "### CVSS Rescoring",
            "triager-first-poc-authoring", "poc-tooling-policy",
            "<resolved-packet>/<target-domain>-<vuln-type>-<FID>.md",
        ):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.skill)
        for name, text in self.refs.items():
            with self.subTest(reference=name):
                self.assertNotIn("````text", text)
                self.assertNotIn("### Report Rules", text)

    def test_mode_material_stays_out_of_new_report_path(self):
        for phrase in (
            "_archive/", '"my report"', "If the PoC fails:", "Create the accounts you need",
            "**IDOR / BOLA**", "Race condition + Financial endpoint",
        ):
            with self.subTest(phrase=phrase):
                self.assertNotIn(phrase, self.skill)
        self.assertIn("Race condition + Financial endpoint", self.escalation)
        self.assertIn("load `references/escalation-paths.md`", self.skill.split("## PHASE 4:", 1)[1].split("## PHASE 5:", 1)[0])

    def test_reproduce_and_fix_principle_replaces_priority_over_brevity(self):
        self.assertIn("Give triage what they need to reproduce and fix it, and no more.", self.skill)
        self.assertIn("Steps must still let triage reproduce the bug", self.skill)
        for name, text in (("SKILL.md", self.skill), ("README.md", self.readme), *self.refs.items()):
            with self.subTest(file=name):
                self.assertNotIn("priority over brevity", text)

    def test_related_skills_footer_uses_conditional_edges(self):
        footer = self.skill.split("## Related skills", 1)[1]
        bullets = [line for line in footer.splitlines() if line.startswith("- ")]
        self.assertTrue(bullets)
        for line in bullets:
            with self.subTest(line=line):
                self.assertTrue(line.startswith("- If "), line)


if __name__ == "__main__":
    unittest.main()
