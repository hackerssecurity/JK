# Evaluation of Mitigation Effectiveness

Use the following structure in your report.

## Attack 1: Unauthorized access to protected route
- **Goal:** Access a protected page without login
- **Expected risk:** Sensitive data exposure
- **Defense:** `@login_required`
- **Observed result:** Request redirects to login page
- **Conclusion:** Mitigation effective

## Attack 2: Brute-force login attempts
- **Goal:** Guess password using repeated login attempts
- **Expected risk:** Account compromise
- **Defense:** Failed login counter + temporary lockout
- **Observed result:** Account locked after threshold exceeded
- **Conclusion:** Mitigation effective against repeated rapid guessing

## Attack 3: Attempt login during lockout
- **Goal:** Authenticate with correct password while account is locked
- **Expected risk:** Bypass lockout control
- **Defense:** Server-side lockout enforcement using `lockout_until`
- **Observed result:** Correct password is still rejected during lockout period
- **Conclusion:** Lockout is enforced correctly

## Attack 4: Session inspection
- **Goal:** Inspect whether cookies are handled securely
- **Expected risk:** Session theft or unsafe reuse
- **Defense:** `HttpOnly`, `SameSite=Lax`, inactivity timeout, session clearing
- **Observed result:** Cookie flags visible and session behavior controlled
- **Conclusion:** Session handling is improved compared with a weak baseline

## Limitations
- No MFA yet
- No password reset flow yet
- No CAPTCHAs or IP-based rate limiting
- Secure cookie flag is disabled locally because the demo runs on HTTP

