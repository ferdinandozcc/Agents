# Account Security Backlog

**Assumptions** (tell me if any are wrong and I'll revise the stories):
- Email and password is the only sign-in method. There's no social login or SSO.
- 2FA uses a TOTP authenticator app. SMS is out of scope.
- Accounts already exist, so sign-up isn't covered.

**Questions for you:**
1. Is 2FA optional or mandatory for some roles, such as admins?
2. Do you have password policy requirements, such as minimum length or breach-list checks?

The estimates come from the estimation tool. Several came out at 5 points, so run them through team refinement.

---

## Theme 1: Email Sign-In

### 1. Sign in with email and password
**Story:** As a registered user, I want to sign in with my email and password so that I can access my account securely.
**Acceptance criteria:**
- Given valid credentials, when I submit the sign-in form, then I'm authenticated and taken to my dashboard.
- Given an incorrect email or password, when I submit, then I see a generic "Email or password is incorrect" message that doesn't reveal which was wrong.
- Given empty or malformed fields, when I submit, then I see inline validation errors.
- Given I'm signed in, when the session is created, then it uses a secure, HTTP-only cookie or token with a defined expiry.
- Given I'm on the form, then I can reach "Forgot password?" from it.

**Points:** 5
**Dependencies:** None
**Labels:** `frontend` `backend` `API` `auth`

### 2. Rate-limit and lock after failed sign-ins
**Story:** As an account owner, I want repeated failed sign-in attempts to be rate-limited or temporarily locked so that attackers can't brute-force my password.
**Acceptance criteria:**
- Given 5 consecutive failed attempts, when a 6th is made, then the account or IP is temporarily locked for a configurable period (e.g. 15 minutes).
- Given a locked account, when someone tries to sign in, then they see a message that says when they can retry.
- Given a lockout occurs, then the account owner is emailed a notice.
- Given a successful sign-in, then the failed-attempt counter resets.

**Points:** 5
**Dependencies:** Story 1
**Labels:** `backend` `API` `security`

---

## Theme 2: Password Reset

### 3. Request a password reset link
**Story:** As a user who forgot my password, I want to request a reset link by email so that I can regain access to my account.
**Acceptance criteria:**
- Given I'm on the sign-in page, when I click "Forgot password?", then I can enter my email address.
- Given any well-formed email, when I submit, then I see the same confirmation message whether or not an account exists, to prevent account enumeration.
- Given a registered email, when I submit, then a single-use reset link is emailed within 1 minute.
- Given the link, then it expires after a set period (e.g. 60 minutes).
- Given repeated requests, then reset emails are rate-limited per email and per IP.

**Points:** 5
**Dependencies:** Transactional email service
**Labels:** `frontend` `backend` `API` `email`

### 4. Set a new password via reset link
**Story:** As a user with a reset link, I want to set a new password so that I can sign in again.
**Acceptance criteria:**
- Given a valid link, when I open it, then I see a "new password" form.
- Given an expired, used, or invalid link, when I open it, then I see an error and an option to request a new link.
- Given a new password that meets the policy, when I submit, then my password is updated and the link is invalidated.
- Given a new password that fails the policy, then I see which rules aren't met.
- Given a successful reset, then all my existing sessions are signed out.
- Given a successful reset, then I'm redirected to sign in with a success message.

**Points:** 5
**Dependencies:** Story 3
**Labels:** `frontend` `backend` `API` `security`

### 5. Notify the user when their password changes
**Story:** As a user, I want to receive an email when my password is changed so that I can detect unauthorized changes.
**Acceptance criteria:**
- Given my password is changed by reset or in settings, then I receive an email within 1 minute.
- The email includes the date and time, approximate location or device, and a "This wasn't me" link to secure my account.
- The email never contains the password or a reset token.

**Points:** 3
**Dependencies:** Story 4, email service
**Labels:** `backend` `email` `security`

---

## Theme 3: Two-Factor Authentication (2FA)

### 6. Enable 2FA with an authenticator app
**Story:** As a security-conscious user, I want to enable two-factor authentication using an authenticator app so that my account is protected even if my password is compromised.
**Acceptance criteria:**
- Given I'm signed in, when I open Security Settings, then I see an "Enable 2FA" option.
- Given I start setup, then I'm asked to re-enter my password, and then I see a QR code and a manual entry key.
- Given I enter a valid 6-digit code from my app, then 2FA is activated and I see a confirmation.
- Given I enter an invalid or expired code, then I see an error and 2FA stays off.
- Given 2FA is activated, then I'm shown backup codes (Story 8) before I finish.
- Given 2FA is activated, then I receive a confirmation email.

**Points:** 5
**Dependencies:** Story 1, Story 8
**Labels:** `frontend` `backend` `API` `security`

### 7. Verify a 2FA code at sign-in
**Story:** As a user with 2FA enabled, I want to enter a verification code when I sign in so that only I can access my account.
**Acceptance criteria:**
- Given correct email and password, when 2FA is on, then I'm asked for a 6-digit code before a session is created.
- Given a valid code, then I'm signed in.
- Given an invalid code, then I see an error, and repeated failures are rate-limited.
- Given I'm on the 2FA screen, then I can choose "Use a backup code" instead.
- Given I've verified on a device, then I can optionally choose "Trust this device for 30 days".

**Points:** 5
**Dependencies:** Stories 1 and 6
**Labels:** `frontend` `backend` `API` `security`

### 8. Generate and use backup codes
**Story:** As a user enabling 2FA, I want one-time backup codes so that I can still sign in if I lose my device.
**Acceptance criteria:**
- Given I enable 2FA, then I'm shown 10 single-use backup codes once, with options to copy, download, or print them.
- Given I sign in with a backup code, then it works once and is then invalidated.
- Given I've used or lost my codes, then I can regenerate a new set after re-authenticating, and the old set stops working.
- Given codes are stored, then they're hashed and never shown again after the setup screen.
- Given I have 2 or fewer codes left, then I see a prompt to regenerate them.

**Points:** 3
**Dependencies:** Story 6
**Labels:** `frontend` `backend` `security`

### 9. Disable 2FA
**Story:** As a user with 2FA enabled, I want to disable it after re-verifying my identity so that I can manage my security settings.
**Acceptance criteria:**
- Given I'm in Security Settings, when I choose "Disable 2FA", then I must enter my password and a current 2FA or backup code.
- Given I verify successfully, then 2FA is turned off and the stored secret and backup codes are deleted.
- Given 2FA is disabled, then I receive a confirmation email.
- Given verification fails, then 2FA stays on.

**Points:** 5
**Dependencies:** Stories 6 and 7
**Labels:** `frontend` `backend` `API` `security`

---

## Summary
| Theme | Stories | Points |
|---|---|---|
| Email Sign-In | 1–2 | 10 |
| Password Reset | 3–5 | 13 |
| 2FA | 6–9 | 18 |
| **Total** | **9** | **41** |

**Suggested build order:** 1 → 3 → 4 → 2 → 5 → 8 → 6 → 7 → 9

**Out of scope, possible follow-ups:**
- SMS or email 2FA
- Passkeys or WebAuthn
- Account recovery when both the device and backup codes are lost
- Active session and device management