# 🔒 Application security

*A practical path from first fixes to a mature posture*

Security is not a feature you add at the end. It is a set of small, boring habits that make attacks expensive and mistakes survivable. This guide focuses on web and API applications, but the ideas travel.

## Why this matters

Most breaches use well-known weaknesses: missing access checks, injectable queries, leaked keys, outdated dependencies. Fixing the basics removes most of the risk for most projects.

## The mental model

Think in layers. Assume any single defense can fail, and make sure another one catches it.

1. **Reduce what exists:** fewer features, fewer permissions, less data collected.
2. **Verify every request:** who is this, and are they allowed to do this to this object?
3. **Treat all input as hostile:** validate, encode, parameterize.
4. **Protect secrets and data:** encrypt, rotate, never commit.
5. **Detect and recover:** log the right events, back up, rehearse.

## The risks that matter most

| Risk | In plain words | First defense |
|---|---|---|
| Broken access control | Users reach things that are not theirs | Check ownership on the server for every object |
| Injection | Input is run as code or queries | Parameterized queries, output encoding |
| Authentication failures | Weak sign-in or sessions | Strong hashing, rate limits, secure cookies, multi-factor |
| Cryptographic failures | Data exposed in storage or transit | TLS everywhere, managed encryption, no home-made crypto |
| Security misconfiguration | Defaults left on | Hardened baselines, no debug in production |
| Vulnerable components | Known holes in dependencies | Lock files, scans, quick updates |
| Server-side request forgery | The server fetches attacker-chosen URLs | Allow-list destinations |
| Logging gaps | Nobody notices the attack | Log sign-ins, failures and permission changes |

## The playbook

1. **List your assets:** what data, which accounts, which keys would hurt most if lost?
2. **Draw the data flow:** where does input enter, where is it stored, where does it leave?
3. **Lock down identity:** hash passwords with a modern algorithm, limit attempts, offer multi-factor, make sessions short and revocable.
4. **Check authorization everywhere:** not just “is logged in” but “may this user touch this record?”
5. **Validate input at the edge:** type, size, format, allowed values. Encode output for where it lands.
6. **Handle secrets properly:** environment or a secrets service, never in code or logs, rotate after any leak.
7. **Keep dependencies healthy:** pin versions, scan on every change, update on a schedule.
8. **Log and alert:** record security-relevant events and alert on spikes.
9. **Back up and rehearse:** restore from backup at least twice a year.

## Common mistakes

- Checking permissions only in the user interface.
- Building SQL by joining strings.
- Putting tokens in local storage when a protected cookie would do.
- Returning detailed errors or stack traces to users.
- Allowing unlimited login attempts and password resets.
- Committing a key “just for now”.
- Treating a scanner report as proof of security.
- Logging whole requests, including passwords and tokens.

## Worked example: hardening a sign-in flow

| Step | Change |
|---|---|
| Passwords | Hash with argon2id; minimum length 10; check against common-password lists |
| Attempts | Five failures per account and per address in 10 minutes, then slow down |
| Messages | “Email or password is incorrect” whether or not the account exists |
| Sessions | HttpOnly, Secure, SameSite cookies; 30-minute idle timeout; rotate after login |
| Reset | Single-use link, 15-minute expiry, invalidate sessions afterward |
| Logging | Record success and failure with a hashed identifier, never the password |
| Test | Try another user’s record id and confirm the server refuses |

## When to do what

| Situation | Do this |
|---|---|
| You found a leaked key | Revoke it first, then clean history, then investigate use |
| A dependency has a critical fix | Update within days and note it in the changelog |
| You are unsure about a design | Write a threat model on one page and review it |
| You need an outside check | Hire a scoped test on a staging copy, with time reserved to fix |

## Checklist

- [ ] Every object access is authorized on the server.
- [ ] All queries are parameterized.
- [ ] Passwords hashed; attempts limited; sessions secure.
- [ ] Secrets are outside code and rotatable.
- [ ] Dependencies scanned and locked.
- [ ] Security events logged and monitored.
- [ ] Backups restored successfully this quarter.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`backups`](../skills/security/backups/SKILL.md) | Back up for real |
| [`cors-config`](../skills/security/cors-config/SKILL.md) | Configure CORS |
| [`csrf-protection`](../skills/security/csrf-protection/SKILL.md) | Prevent cross-site request forgery |
| [`dependency-safety`](../skills/security/dependency-safety/SKILL.md) | Safe dependencies |
| [`file-upload-safety`](../skills/security/file-upload-safety/SKILL.md) | Accept uploads safely |
| [`jwt-pitfalls`](../skills/security/jwt-pitfalls/SKILL.md) | Use tokens correctly |
| [`password-storage`](../skills/security/password-storage/SKILL.md) | Store passwords safely |
| [`pii-in-logs`](../skills/security/pii-in-logs/SKILL.md) | Keep personal data out of logs |
| [`privacy-compliance`](../skills/security/privacy-compliance/SKILL.md) | Respect privacy |
| [`rate-limiting`](../skills/security/rate-limiting/SKILL.md) | Limit requests |
| [`secret-rotation`](../skills/security/secret-rotation/SKILL.md) | Rotate secrets |
| [`session-auth`](../skills/security/session-auth/SKILL.md) | Safe sessions |
| [`sql-injection`](../skills/security/sql-injection/SKILL.md) | Prevent SQL injection |
| [`supply-chain`](../skills/security/supply-chain/SKILL.md) | Defend the build pipeline |
| [`xss-prevention`](../skills/security/xss-prevention/SKILL.md) | Prevent cross-site scripting |
| [`api-authorization`](../skills/cybersecurity/api-authorization/SKILL.md) | Check permissions on every request |
| [`bug-bounty-basics`](../skills/cybersecurity/bug-bounty-basics/SKILL.md) | Run a responsible disclosure program |
| [`ci-secrets-safety`](../skills/cybersecurity/ci-secrets-safety/SKILL.md) | Protect secrets in pipelines |
| [`container-security`](../skills/cybersecurity/container-security/SKILL.md) | Secure containers |
| [`deserialization-safety`](../skills/cybersecurity/deserialization-safety/SKILL.md) | Handle serialized data safely |
| [`encryption-at-rest`](../skills/cybersecurity/encryption-at-rest/SKILL.md) | Encrypt stored data |
| [`input-sanitization-layers`](../skills/cybersecurity/input-sanitization-layers/SKILL.md) | Defend in depth against bad input |
| [`key-management`](../skills/cybersecurity/key-management/SKILL.md) | Manage cryptographic keys |
| [`mfa-rollout`](../skills/cybersecurity/mfa-rollout/SKILL.md) | Introduce multi-factor authentication |
| [`oauth-basics`](../skills/cybersecurity/oauth-basics/SKILL.md) | Sign-in with OAuth safely |
| [`password-reset-flow`](../skills/cybersecurity/password-reset-flow/SKILL.md) | Reset passwords safely |
| [`penetration-test-prep`](../skills/cybersecurity/penetration-test-prep/SKILL.md) | Prepare for a security test |
| [`phishing-awareness`](../skills/cybersecurity/phishing-awareness/SKILL.md) | Reduce phishing risk |
| [`secure-defaults`](../skills/cybersecurity/secure-defaults/SKILL.md) | Make the safe choice the default |
| [`security-headers`](../skills/cybersecurity/security-headers/SKILL.md) | Set protective HTTP headers |
| [`security-logging`](../skills/cybersecurity/security-logging/SKILL.md) | Log what matters for security |
| [`ssrf-prevention`](../skills/cybersecurity/ssrf-prevention/SKILL.md) | Stop server-side request forgery |
| [`threat-modeling`](../skills/cybersecurity/threat-modeling/SKILL.md) | Think like an attacker early |
| [`tls-configuration`](../skills/cybersecurity/tls-configuration/SKILL.md) | Configure TLS correctly |
| [`vulnerability-triage`](../skills/cybersecurity/vulnerability-triage/SKILL.md) | Handle vulnerability reports |
