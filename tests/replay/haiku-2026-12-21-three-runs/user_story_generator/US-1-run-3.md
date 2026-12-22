# Account Security Backlog: Sign-In, Password Recovery, and Two-Factor Authentication

**Assumptions** (see questions at the end):
- Email and password are the primary credentials. No social login.
- 2FA uses time-based one-time passwords (TOTP) from an authenticator app. SMS is out of scope.
- An email-sending service already exists.

---

## Theme 1: Sign-In

### SEC-101: Sign in with email and password
**User story:** As a registered user, I want to sign in with my email address and password so that I can access my account securely.

**Acceptance criteria:**
- [ ] Given I am on the sign-in page, when I enter a registered email and the correct password, then I am signed in and redirected to my dashboard.
- [ ] Given I enter an unregistered email or a wrong password, when I submit, then I see a generic "Invalid email or password" message that does not reveal which field was wrong.
- [ ] Given I have failed sign-in 5 times within 15 minutes, when I try again, then I am temporarily blocked for 15 minutes and see a message explaining the wait time.
- [ ] Given I am signed in, when I close the browser and reopen the app within 30 days with "Remember me" checked, then I remain signed in. Without "Remember me," the session ends when the browser closes.
- [ ] Given the sign-in form, when I submit, then the password is sent over HTTPS only and never appears in URLs or logs.

**Story points:** 3
**Dependencies:** None
**Labels:** `backend`, `frontend`, `API`, `security`, `must-have`

---

## Theme 2: Password Recovery

### SEC-102: Request a password reset link
**User story:** As a registered user, I want to request a password reset link by email so that I can regain access to my account if I forget my password.

**Acceptance criteria:**
- [ ] Given I am on the "Forgot password" page, when I enter a registered email, then I receive an email with a reset link within 2 minutes.
- [ ] Given I enter an unregistered email, when I submit, then I see the same confirmation message as for a registered email, so the form cannot be used to discover accounts.
- [ ] Given I request a reset, when the link is generated, then it expires after 60 minutes and can be used only once.
- [ ] Given I have requested 3 reset emails within 1 hour, when I request another, then the request is rate-limited and no email is sent.
- [ ] Given a reset email is sent, when I open it, then it comes from a verified sender and contains no password or sensitive account data.

**Story points:** 3
**Dependencies:** SEC-101 (shares the sign-in page and account lookup); email service
**Labels:** `backend`, `frontend`, `API`, `email`, `security`, `must-have`

### SEC-103: Set a new password from a reset link
**User story:** As a registered user, I want to set a new password using a time-limited reset link so that I can regain access to my account securely.

**Acceptance criteria:**
- [ ] Given I open a valid reset link, when I enter a new password that meets the password policy and confirm it, then my password is updated and I am redirected to sign in.
- [ ] Given I open an expired, used, or invalid reset link, when the page loads, then I see an error and a button to request a new link.
- [ ] Given I set a new password, when the change is saved, then all other active sessions for my account are signed out.
- [ ] Given I choose a new password, when it matches one of my last 5 passwords or fails the password policy (minimum 12 characters, checked against known breached passwords), then I see a specific error and the password is not saved.
- [ ] Given my password is changed, when the change completes, then I receive a notification email that tells me to contact support if I did not make the change.

**Story points:** 5
**Dependencies:** SEC-102 (generates the reset token)
**Labels:** `backend`, `frontend`, `API`, `email`, `security`, `must-have`

---

## Theme 3: Two-Factor Authentication (2FA)

### SEC-104: Turn on two-factor authentication with an authenticator app
**User story:** As a security-conscious user, I want to turn on two-factor authentication with an authenticator app and receive recovery codes so that my account stays protected even if my password is compromised.

**Acceptance criteria:**
- [ ] Given I am signed in and open Security settings, when I choose "Turn on 2FA," then I see a QR code and a manual setup key for a TOTP authenticator app.
- [ ] Given I scan the QR code, when I enter the 6-digit code from my app, then 2FA is enabled only if the code is valid (30-second window, ±1 step tolerance).
- [ ] Given 2FA is enabled, when setup completes, then I am shown 10 single-use recovery codes and must confirm I have saved them before finishing.
- [ ] Given I cancel setup before entering a valid code, when I leave the page, then 2FA stays off and no secret is saved as active.
- [ ] Given 2FA is enabled, when I view Security settings, then I see the status "On" and the date it was turned on. Recovery codes are shown masked and can be regenerated after I re-enter my password.

**Story points:** 8
**Dependencies:** SEC-101 (requires an authenticated session)
**Labels:** `backend`, `frontend`, `API`, `security`, `UX`, `must-have`

### SEC-105: Complete sign-in with a 2FA code
**User story:** As a user with two-factor authentication enabled, I want to enter a verification code after my password so that I can complete sign-in only when I have my second factor.

**Acceptance criteria:**
- [ ] Given I enter the correct email and password and 2FA is on, when I submit, then I am taken to a verification step and am not signed in yet.
- [ ] Given I am on the verification step, when I enter the correct current 6-digit code, then I am signed in.
- [ ] Given I enter an incorrect code 5 times, when I try again, then the attempt is locked for 15 minutes and I see a clear message.
- [ ] Given a 2FA code is accepted, when the same code is entered again within its 30-second window, then it is rejected (replay protection).
- [ ] Given I am on the verification step, when I choose "Use a recovery code," then I can enter a recovery code instead (SEC-106).

**Story points:** 5
**Dependencies:** SEC-101, SEC-104
**Labels:** `backend`, `frontend`, `API`, `security`, `must-have`

### SEC-106: Sign in with a recovery code
**User story:** As a user with two-factor authentication enabled, I want to sign in with a single-use recovery code if I lose my authenticator device so that I am not locked out of my account.

**Acceptance criteria:**
- [ ] Given I am on the 2FA verification step, when I enter a valid unused recovery code, then I am signed in.
- [ ] Given I use a recovery code, when sign-in succeeds, then that code is marked as used and cannot be used again.
- [ ] Given I have used a recovery code, when I open Security settings, then I see how many unused codes remain and am prompted to regenerate the set when fewer than 3 remain.
- [ ] Given I enter an invalid or already-used recovery code, when I submit, then I see a generic error and the attempt counts toward the same lockout limit as SEC-105.
- [ ] Given I sign in with a recovery code, when sign-in completes, then I am prompted to set up a new authenticator app before my next sign-in, or I may keep 2FA on with new recovery codes.

**Story points:** 3
**Dependencies:** SEC-104, SEC-105
**Labels:** `backend`, `frontend`, `API`, `security`, `UX`, `should-have`

---

## Dependency Map

```
SEC-101 Sign in
 ├── SEC-102 Request reset ── SEC-103 Set new password
 └── SEC-104 Enable 2FA ── SEC-105 2FA sign-in ── SEC-106 Recovery code
```

**Suggested sprint order:** SEC-101 → SEC-102 → SEC-103 and SEC-104 in parallel → SEC-105 → SEC-106

---

## Story Point Notes

The estimation tool returned 5 points for all six stories, because the inputs were similar. I adjusted for relative complexity: SEC-104 is the largest because it covers secret generation, QR setup, and recovery code handling. SEC-101 and SEC-102 are smaller, and SEC-106 is a narrow extension of SEC-105. Re-estimate with your team before committing.

---

## Open Questions

1. **Scope of 2FA methods:** Should SMS or email codes be offered as a second factor, or is authenticator app plus recovery codes enough for v1?
2. **Session and account rules:** Should we require 2FA for all users, or make it optional? Also, do you have a minimum password policy from security or compliance that overrides the 12-character default I used?