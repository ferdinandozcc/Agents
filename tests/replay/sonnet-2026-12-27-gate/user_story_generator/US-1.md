# Epic: Account Security

**Assumptions (please correct any that are wrong):**
- Accounts already exist. Registration is out of scope.
- 2FA uses an authenticator app (TOTP). SMS and email codes are out of scope.
- 2FA is optional and opt-in.

**Questions for you:**
1. Do you need SMS or hardware key (WebAuthn) support for 2FA, or is an authenticator app enough for this release?
2. Are there existing password rules, such as minimum length or complexity? I used "meets current password policy" below.

---

## Theme 1: Email Sign-in

### Story 1.1: Sign in with email and password
**User story:** As a registered user, I want to sign in with my email and password so that I can securely access my account.
**Acceptance criteria:**
- [ ] **Given** valid credentials, **when** I submit the sign-in form, **then** I am signed in and taken to my dashboard.
- [ ] **Given** an incorrect email or password, **when** I submit, **then** I see a generic "Email or password is incorrect" message that doesn't reveal which was wrong.
- [ ] **Given** the email is in a different letter case than at registration, **when** I sign in, **then** it is matched case-insensitively.
- [ ] **Given** empty or badly formatted fields, **when** I submit, **then** I see inline validation errors.
- [ ] **Given** I'm on the sign-in form, **then** the password field is masked and has a show/hide toggle.

**Points:** 5
**Dependencies:** None
**Labels:** `frontend` `backend` `API` `auth`

### Story 1.2: Temporary protection after repeated failed sign-ins
**User story:** As an account owner, I want my account temporarily protected after repeated failed sign-in attempts so that attackers can't guess my password.
**Acceptance criteria:**
- [ ] **Given** 5 consecutive failed attempts, **when** I try again, **then** sign-in is blocked for 15 minutes (configurable).
- [ ] **Given** I'm blocked, **then** I see a message with the wait time and a link to reset my password.
- [ ] **Given** a successful sign-in, **then** the failed-attempt counter resets.
- [ ] **Given** a block is triggered, **then** the account owner receives an email notification.

**Points:** 5
**Dependencies:** 1.1
**Labels:** `backend` `API` `security` `UX`

---

## Theme 2: Password Reset

### Story 2.1: Request a password reset link
**User story:** As a user who forgot my password, I want to request a reset link by email so that I can regain access to my account.
**Acceptance criteria:**
- [ ] **Given** I click "Forgot password?" on the sign-in page, **then** I see a form asking for my email.
- [ ] **Given** I submit any valid-format email, **then** I see the same confirmation message whether or not an account exists, to prevent account enumeration.
- [ ] **Given** the email belongs to an account, **then** a single-use reset link is sent that expires after 30 minutes.
- [ ] **Given** I request another link, **then** the earlier link is invalidated.
- [ ] **Given** repeated requests, **then** requests are rate-limited per email and per IP.

**Points:** 5
**Dependencies:** Transactional email service
**Labels:** `frontend` `backend` `API` `email` `security`

### Story 2.2: Set a new password from the reset link
**User story:** As a user with a reset link, I want to set a new password so that I can sign in again.
**Acceptance criteria:**
- [ ] **Given** a valid link, **when** I open it, **then** I see a form to enter and confirm a new password.
- [ ] **Given** an expired, used, or invalid link, **when** I open it, **then** I see an error and an option to request a new link.
- [ ] **Given** a password that doesn't meet policy, **when** I submit, **then** I see which requirements are unmet.
- [ ] **Given** a successful reset, **then** all existing sessions are signed out and I'm directed to sign in.
- [ ] **Given** the account has 2FA enabled, **then** 2FA is still required at the next sign-in.

**Points:** 5
**Dependencies:** 2.1
**Labels:** `frontend` `backend` `API` `security`

### Story 2.3: Notification when the password changes
**User story:** As an account owner, I want to receive an email when my password is changed so that I can spot unauthorized changes.
**Acceptance criteria:**
- [ ] **Given** my password changes by reset or from settings, **then** I receive an email within 1 minute.
- [ ] **Given** I read the email, **then** it shows the time and approximate location or device, and a "This wasn't me" link to secure my account.
- [ ] **Given** the email, **then** it never contains the password.

**Points:** 3
**Dependencies:** 2.2, transactional email service
**Labels:** `backend` `email` `security`

---

## Theme 3: Two-Factor Authentication (2FA)

### Story 3.1: Turn on 2FA with an authenticator app
**User story:** As a security-conscious user, I want to enable two-factor authentication with an authenticator app so that my account stays safe even if my password is stolen.
**Acceptance criteria:**
- [ ] **Given** I'm signed in, **when** I open Security Settings and choose "Enable 2FA", **then** I'm asked to re-enter my password.
- [ ] **Given** I've confirmed my password, **then** I see a QR code and a manual setup key.
- [ ] **Given** I enter a valid 6-digit code from my app, **then** 2FA is enabled and I see a confirmation.
- [ ] **Given** I enter an invalid or expired code, **then** I see an error and 2FA stays off.
- [ ] **Given** 2FA is enabled, **then** I'm shown my recovery codes (see 3.3) before setup completes.
- [ ] **Given** 2FA is enabled, **then** I receive a confirmation email.

**Points:** 5
**Dependencies:** 1.1, 3.3
**Labels:** `frontend` `backend` `API` `security` `UX`

### Story 3.2: Enter a verification code at sign-in
**User story:** As a user with 2FA enabled, I want to enter a verification code when I sign in so that only I can access my account.
**Acceptance criteria:**
- [ ] **Given** correct email and password and 2FA enabled, **then** I'm taken to a code entry screen rather than signed in directly.
- [ ] **Given** a valid code, **then** I'm signed in.
- [ ] **Given** an invalid code, **then** I see an error, and after 5 failures I'm sent back to the sign-in step.
- [ ] **Given** a code that was already used, **then** it is rejected.
- [ ] **Given** the code screen, **then** I can choose "Use a recovery code" instead.

**Points:** 5
**Dependencies:** 3.1
**Labels:** `frontend` `backend` `API` `security`

### Story 3.3: Recovery codes
**User story:** As a user with 2FA enabled, I want to receive one-time recovery codes so that I can still access my account if I lose my device.
**Acceptance criteria:**
- [ ] **Given** I enable 2FA, **then** 10 single-use recovery codes are generated and shown once.
- [ ] **Given** the codes are displayed, **then** I can copy or download them, and I must confirm I've saved them before continuing.
- [ ] **Given** I sign in with a valid recovery code, **then** it is consumed and can't be used again.
- [ ] **Given** I regenerate codes from settings after re-authenticating, **then** the old codes are invalidated.
- [ ] **Given** codes are stored, **then** they are stored hashed, not in plain text.

**Points:** 5
**Dependencies:** None, but ships with 3.1
**Labels:** `frontend` `backend` `API` `security`

### Story 3.4: Turn off 2FA
**User story:** As a user with 2FA enabled, I want to turn off two-factor authentication after confirming my identity so that I can change my security setup.
**Acceptance criteria:**
- [ ] **Given** I choose "Disable 2FA", **then** I must enter my password and a valid 2FA or recovery code.
- [ ] **Given** I confirm successfully, **then** 2FA is disabled and the stored secret and recovery codes are deleted.
- [ ] **Given** 2FA is disabled, **then** I receive an email notification.
- [ ] **Given** verification fails, **then** 2FA stays enabled and I see an error.

**Points:** 5
**Dependencies:** 3.1
**Labels:** `frontend` `backend` `API` `security`

---

## Summary

| Theme | Stories | Points |
|---|---|---|
| Email Sign-in | 2 | 10 |
| Password Reset | 3 | 13 |
| 2FA | 4 | 20 |
| **Total** | **9** | **43** |

**Suggested order:** 1.1, then 2.1 and 2.2 (parallel), then 3.3 and 3.1, then 3.2. Stories 1.2, 2.3, and 3.4 can follow.

**Out of scope (candidates for later):** SMS or WebAuthn 2FA, "remember this device", social sign-in, and admin-enforced 2FA.