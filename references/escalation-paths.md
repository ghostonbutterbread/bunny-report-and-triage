# Escalation paths and chaining

`SKILL.md` Phase 4 loads this before severity is set. Check the entry for the finding's class and the chaining list, then return to Phase 4.

These are hypothesis prompts only in report-only mode: reason about them against the existing evidence pointers, and do not test a chain or contact a target. For a separately authorized live escalation, follow `references/live-validation.md` and use **chromium-test**'s provisioned Chromium browser and owned fixtures within its bounded assignment.

## Escalation paths by vuln class

**IDOR / BOLA**
- Read-only → Read+Write (try PUT/PATCH/DELETE with other users' IDs)
- Single record → Broader access (use a bounded set of controlled records to assess whether the pattern generalizes)
- User data → Admin data (try admin-level resource IDs)
- Same-tenant → Cross-tenant (try org/tenant ID swaps)
- Check if PII/financial data exposed (regulatory impact: GDPR, HIPAA, PCI)

**XSS**
- Reflected → Stored (inject into fields that persist)
- Alert box → Access to session data or privileged actions (demonstrate with a controlled test account)
- Session access → Full ATO (prove with controlled accounts when possible)
- User context → Admin context (trigger XSS as admin user)
- XSS → CSRF bypass (use XSS to perform privileged actions)

**SSRF**
- External → Internal (hit 127.0.0.1, 169.254.169.254, internal hostnames)
- HTTP-only fetch → other URI schemes, only under a separately authorized live test
- Cloud metadata → Credential exposure (confirm only to the extent authorized)
- Internal service → RCE (chain with unauthenticated internal services)

**SQL Injection**
- Single column → Broader database access (use bounded queries and controlled records)
- Read → Write (`INSERT`, `UPDATE` via stacked queries)
- Data extraction → File read/write (`LOAD_FILE`, `INTO OUTFILE`)
- Data extraction → RCE (`xp_cmdshell`, UDFs)

**Auth Bypass**
- Single account → Any account
- User accounts → Admin accounts
- Auth bypass → Persistent access (demonstrate with a controlled test account)
- Auth bypass → MFA bypass

**Privilege Escalation**
- User → Admin
- Read-only → Read-write
- Single function → Full admin panel
- Can you modify security settings (disable MFA, change passwords)?
- Cross-tenant access?

**Open Redirect**
- Standalone → Chain with OAuth token theft (redirect_uri manipulation)
- Chain with SSO flows → ATO
- Test `javascript:` and `data:` URI schemes

**File Upload**
- Image → Web shell (test extension bypass, content-type manipulation)
- Upload → Path traversal (directory traversal in filename)
- SVG upload → Stored XSS

## Chaining

Consider compound impact, but do not test a chain live without a separate bounded authorization:

1. Info disclosure + IDOR → Proven full exploitation with real IDs
2. Open redirect + OAuth → Token theft → ATO
3. XSS + CSRF → Privileged action execution
4. SSRF + Cloud metadata → Cloud infrastructure takeover
5. Race condition + Financial endpoint → Double-spend / balance manipulation
6. Any bug + Admin access → Maximum impact demonstration
