# Account Security Backlog

**Assumptions** (tell me if any are wrong and I'll revise):
- Accounts already exist, so registration is out of scope.
- 2FA uses an authenticator app (TOTP). SMS and email codes are out of scope.
- 2FA is optional and opt-in.
- Reset links are sent by email.

**Questions for you**
1. Do you need SSO/social login, or only email and password?
2. Should 2FA ever be mandatory, for example for admins?

---

## Theme 1: Email Sign-In

### 1.1 Sign in with email and password
**Story:** As a registered user, I want to sign in with my email and password so that I can securely access my account.

**Acceptance criteria**
- [ ] **Given** valid credentials, **when** I submit the sign-in form, **then** I'm authenticated and taken to my dashboard.
- [ ] **Given** an incorrect email or password, **when** I submit, **then** I see a generic "Email or password is incorrect" message that doesn't reveal which one was wrong.
- [ ] **Given** an empty or malformed email, **when** I submit, **then** I see inline validation and no request is sent.
- [ ] **Given** I'm signed in, **when** I close and reopen the browser, **then** my session follows the configured session-expiry policy.
- [ ] Passwords are never logged or returned in API responses, and the form is served over HTTPS only.

**Estimate:** 5 points
**Dependencies:** Existing user/credential store
**Labels:** `frontend` `backend` `API` `auth`

### 1.2 Throttle repeated failed sign-ins
**Story:** As an account owner, I want repeated failed sign-in attempts to be throttled or temporarily locked so that attackers can't brute-force my password.

**Acceptance criteria**
- [ ] **Given** 5 consecutive failed attempts (configurable), **when** I try again, **then** sign-in is blocked for a cooldown period and I see a message saying so.
- [ ] **Given** the lockout period has elapsed, **when** I sign in with valid credentials, **then** I'm authenticated and the failure counter resets.
- [ ] **Given** a lockout is triggered, **then** the account owner gets an email notification.
- [ ] Throttling applies per account and per IP, and the response for locked and non-existent accounts is indistinguishable.

**Estimate:** 5 points
**Dependencies:** 1.1
**Labels:** `backend` `API` `security`

---

## Theme 2: Password Reset

### 2.1 Request a password reset link
**Story:** As a user who forgot my password, I want to request a password reset link by email so that I can regain access to my account.

**Acceptance criteria**
- [ ] **Given** I click "Forgot password?" on the sign-in page, **then** I see a form asking for my email.
- [ ] **Given** I submit any well-formed email, **then** I see the same confirmation message whether or not an account exists (to prevent account enumeration).
- [ ] **Given** the email belongs to an account, **then** a single-use reset link is emailed, expiring in 30 minutes (configurable).
- [ ] **Given** I request a new link, **then** any earlier unused links are invalidated.
- [ ] Reset requests are rate-limited per email and per IP.

**Estimate:** 5 points
**Dependencies:** Transactional email service
**Labels:** `frontend` `backend` `API` `email` `security`

### 2.2 Set a new password from a reset link
**Story:** As a user with a reset link, I want to set a new password so that I can sign in again.

**Acceptance criteria**
- [ ] **Given** a valid, unexpired link, **when** I open it, **then** I see a form to enter and confirm a new password.
- [ ] **Given** the passwords match and meet policy (for example, minimum length and not a known-breached password), **when** I submit, **then** my password is updated and I'm redirected to sign in.
- [ ] **Given** the link is expired, already used, or invalid, **when** I open it, **then** I see an error and an option to request a new link.
- [ ] **Given** the password doesn't meet policy, **then** I see clear inline guidance on what's missing.
- [ ] **Given** my password was reset, **then** all my existing sessions are signed out.
- [ ] **Given** the link has been used once, **then** it can't be used again.

**Estimate:** 5 points
**Dependencies:** 2.1
**Labels:** `frontend` `backend` `API` `security`

### 2.3 Notify user when password changes
**Story:** As a user, I want to receive an email notification when my password is changed so that I can detect unauthorized changes.

**Acceptance criteria**
- [ ] **Given** my password is changed by reset or by any other method, **then** an email is sent to my address within 1 minute.
- [ ] **Given** the email is sent, **then** it includes the date, time, approximate location or device, and a "This wasn't me" link to secure my account.
- [ ] The email never contains the password or any reset token.

**Estimate:** 3 points
**Dependencies:** 2.2, email service
**Labels:** `backend` `email` `security`

---

## Theme 3: Two-Factor Authentication (2FA)

### 3.1 Enable 2FA with an authenticator app
**Story:** As a security-conscious user, I want to enable two-factor authentication with an authenticator app so that my account is protected even if my password is compromised.

**Acceptance criteria**
- [ ] **Given** I'm signed in, **when** I open Security Settings and choose "Enable 2FA", **then** I'm asked to re-enter my password.
- [ ] **Given** I've re-authenticated, **then** I see a QR code and a manual setup key.
- [ ] **Given** I enter a valid 6-digit code from my app, **then** 2FA is activated and I see a confirmation.
- [ ] **Given** I enter an invalid or expired code, **then** I see an error and 2FA stays off.
- [ ] **Given** setup is abandoned partway, **then** 2FA is not enabled and the pending secret expires.
- [ ] The secret is stored encrypted at rest.

**Estimate:** 5 points
**Dependencies:** 1.1
**Labels:** `frontend` `backend` `API` `security`

### 3.2 Verify a 2FA code at sign-in
**Story:** As a user with 2FA enabled, I want to enter a verification code when signing in so that only I can access my account.

**Acceptance criteria**
- [ ] **Given** 2FA is on and I enter valid credentials, **then** I'm prompted for a 6-digit code before I get a session.
- [ ] **Given** I enter a valid code, **then** I'm signed in.
- [ ] **Given** I enter an invalid code, **then** I see an error and can retry.
- [ ] **Given** 5 failed code attempts (configurable), **then** the sign-in attempt is locked and I must start over.
- [ ] A code that has already been used can't be reused.

**Estimate:** 5 points
**Dependencies:** 1.1, 3.1
**Labels:** `frontend` `backend` `API` `security`

### 3.3 Generate backup recovery codes
**Story:** As a user with 2FA enabled, I want to receive one-time backup codes so that I can still sign in if I lose my authenticator device.

**Acceptance criteria**
- [ ] **Given** I complete 2FA setup, **then** I'm shown 10 single-use backup codes once, with options to copy, download, or print.
- [ ] **Given** I'm at the 2FA prompt, **when** I choose "Use a backup code" and enter a valid unused code, **then** I'm signed in and that code is invalidated.
- [ ] **Given** I enter a used or invalid backup code, **then** I see an error.
- [ ] **Given** I have 2 or fewer codes left, **then** I'm prompted to generate new ones.
- [ ] Backup codes are stored hashed, never in plaintext.

**Estimate:** 5 points
**Dependencies:** 3.1, 3.2
**Labels:** `frontend` `backend` `API` `security`

### 3.4 Manage 2FA: disable or regenerate codes
**Story:** As a user with 2FA enabled, I want to disable 2FA or regenerate backup codes after re-verifying my identity so that I can manage my security settings safely.

**Acceptance criteria**
- [ ] **Given** I choose "Disable 2FA" or "Regenerate backup codes", **then** I must confirm my password and a current 2FA code.
- [ ] **Given** I verify successfully, **when** I disable 2FA, **then** the secret and backup codes are deleted and 2FA is off.
- [ ] **Given** I regenerate backup codes, **then** the old set is invalidated immediately and the new set is shown once.
- [ ] **Given** either action completes, **then** I receive an email notification.

**Estimate:** 5 points
**Dependencies:** 3.1, 3.3, email service
**Labels:** `frontend` `backend` `API` `security`

---

## Summary

| Theme | Stories | Points |
|---|---|---|
| Email Sign-In | 2 | 10 |
| Password Reset | 3 | 13 |
| 2FA | 4 | 20 |
| **Total** | **9** | **43** |

**Suggested order:** 1.1 → 2.1 → 2.2 → 3.1 → 3.2 → 3.3, then 1.2, 2.3 and 3.4.

**Open item:** Account recovery when a user loses both their authenticator and their backup codes isn't covered. It usually needs a support-assisted or identity-verified flow, so I can write that as a separate story if you want it.