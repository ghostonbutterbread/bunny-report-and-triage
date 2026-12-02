# Live validation (separate authorization only)

Load this only when a separate assignment explicitly authorizes live testing under current scope, ownership, side-effect, and program rules. Loading this file or the skill authorizes nothing; report-only work never uses it. `SKILL.md` Phase 2 selects this file; its Source Fidelity and PoC rules still apply.

## Set up test infrastructure

Use owned test accounts only under this separate live authorization, and only when the bounded live test requires them; report-only work does not create accounts. Create test accounts using owned, program-permitted email identities. Load **email-access-policy** to select the right identity and **mail** for its authorized mailbox; mail retrieves verification messages but does not create identities. If no suitable identity is available, ask for one rather than inventing it.

Register accounts on the target using the **chromium-test** skill's provisioned Chromium browser. Open the signup page, fill the form, and capture the resulting account state. Read verification emails through **mail**, open the verification link in the provisioned Chromium browser, and complete account setup.

Create the accounts you need:
- **IDOR/BOLA**: attacker account + victim account
- **Privilege escalation**: low-priv + high-priv accounts
- **Access control**: accounts with different roles
- **Auth bugs**: at least one valid account

## Reproduce the vulnerability

Independently execute the reported PoC against the live target using **chromium-test**'s provisioned Chromium browser. Adapt the steps where necessary to establish whether the underlying flaw actually exists.

- Start with controlled accounts or records and the required attacker/victim roles when applicable
- Execute the complete path from trigger through observable impact, not just the triggering request
- For state changes, compare before and after state; for data exposure, verify unauthorized access to the actual data; for chains, verify each link
- Check a relevant control when feasible so expected behavior is distinguishable from the vulnerability
- Capture screenshots or browser state at the decisive steps using the chosen browser
- Record the HTTP requests/responses that prove exploitation when the PoC depends on them

```bash
# For API-level testing, use curl/httpie directly
curl -s -X POST <endpoint> -H "Authorization: Bearer <token>" -d '<payload>' | head -100
```

If the PoC fails:
- Adapt it: try variations, different parameters, encoding changes
- Check if it was patched: test adjacent endpoints for the same bug class
- If truly dead, stop and tell the user it's not reproducible

## Capture evidence

Save evidence as you go. Save the decisive screenshots or browser state through whichever browser you used, and save relevant HTTP exchanges and response data separately when they prove the finding. Include the decisive evidence in the report or attach it so the triager can access it; local artifacts alone are not evidence for the recipient.

When the PoC depends on custom infrastructure, also preserve the runnable command or script used to create it, its required network placement, and the log output that proves the target reached it. A description such as "configure a listener" is not reproducible setup.

## Live escalation

A live escalation needs its own explicit authorization, scope, and side-effect review. Within that bounded assignment, use **chromium-test**'s provisioned Chromium browser and owned fixtures, and take class prompts from `references/escalation-paths.md`. Do not test a chain live without a separate bounded authorization.
