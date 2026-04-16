# Security Invariants

These are the main security properties enforced by the project:

1. **Passwords are never stored in plaintext.**  
   Only password hashes are stored in the database.

2. **Only authenticated users can access protected pages.**  
   The `/dashboard` route is protected using `@login_required`.

3. **Repeated failed login attempts eventually trigger account lockout.**  
   A user who exceeds the allowed failed attempt threshold cannot authenticate until the lockout expires.

4. **A successful login resets the failure counter.**  
   This avoids unnecessary lockouts after a user proves identity correctly.

5. **Sessions expire after inactivity.**  
   Idle sessions are invalidated after 15 minutes.

6. **Session state is cleared on logout.**  
   This limits session reuse after a user signs out.

7. **State-changing form requests require a valid CSRF token.**  
   This reduces unauthorized cross-site form submission.

8. **Cookies are hardened for safer browser handling.**  
   Session cookies use `HttpOnly` and `SameSite=Lax` in local mode.

