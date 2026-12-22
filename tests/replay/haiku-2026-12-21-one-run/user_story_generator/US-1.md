# Account Security Backlog

**Assumptions:** Email and password are the only sign-in method (no SSO or magic links). 2FA uses time-based one-time passwords (TOTP) from an authenticator app, not SMS. Each email address maps to one account.

**Total estimate:** 36 points across 8 stories in 3 themes.

---

## Theme 1: Sign-In

### US-01: Sign in with email and password
**Labels:** `backend` `frontend` `API` `auth` `must-have`
**Points:** 5
**Dependencies:** None

**User story:** As a registered user, I want to sign in with my email and password so that I can access my account securely.

**Acceptance criteria:**
- [ ] **Given** I am a registered user on the sign-in page, **when** I enter a valid email and password, **then** I am signed in and redirected to my dashboard.
- [ ] **Given** I enter an unregistered email or an incorrect password, **when** I submit the form, **then** I see a generic "Email or password is incorrect" message that does not reveal which field was wrong.
- [ ] **Given** I submit the form with an empty or malformed email, **when** validation runs, **then** I see an inline error and no request is sent.
- [ ] **Given** I am signed in, **when** I close and reopen the browser within my session lifetime, **then** I remain signed in.

---

### US-02: Lock account after repeated failed sign-ins
**Labels:** `backend` `frontend` `API` `security` `must-have`
**Points:** 3
**Dependencies:** US-01

**User story:** As a registered user, I want my account temporarily locked after repeated failed sign-in attempts so that brute-force attacks are blocked.

**Acceptance criteria:**
- [ ] **Given** I have failed to sign in 5 times within 15 minutes, **when** I attempt to sign in again, **then** I see "Too many attempts. Try again in 15 minutes" and the password is not checked.
- [ ] **Given** my account is locked, **when** the lockout period expires, **then** I can sign in again with correct credentials.
- [ ] **Given** a successful sign-in occurs before the lock threshold, **when** the sign-in completes, **then** the failure counter resets to zero.
- [ ] **Given** my account is locked, **when** I request a password reset (US-03), **then** the reset flow still works so I can regain access.

---

## Theme 2: Password Reset

### US-03: Request a password reset email
**Labels:** `backend` `frontend` `API` `email` `must-have`
**Points:** 5
**Dependencies:** US-01

**User story:** As a user who forgot their password, I want to request a password reset link by email so that I can regain access to my account.

**Acceptance criteria:**
- [ ] **Given** I am on the "Forgot password" page, **when** I enter a registered email, **then** I see "If an account exists for that email, we've sent a reset link."
- [ ] **Given** I enter an unregistered email, **when** I submit, **then** I see the same confirmation message and no email is sent.
- [ ] **Given** I submit a reset request, **when** the email is sent, **then** it arrives within 2 minutes and contains a single reset link.
- [ ] **Given** I have requested 3 reset emails within 1 hour, **when** I request another, **then** I see a rate-limit message and no email is sent.

---

### US-04: Set a new password from a reset link
**Labels:** `backend` `frontend` `API` `security` `must-have`
**Points:** 5
**Dependencies:** US-03

**User story:** As a user resetting my password, I want to set a new password through a time-limited, single-use link so that I can regain access securely.

**Acceptance criteria:**
- [ ] **Given** I open a valid reset link, **when** I enter a new password that meets the password policy, **then** my password is updated and I am redirected to sign in.
- [ ] **Given** a reset link is older than 30 minutes, **when** I open it, **then** I see "This link has expired" with an option to request a new one.
- [ ] **Given** I have already used a reset link, **when** I open it again, **then** I see "This link is no longer valid."
- [ ] **Given** I enter a new password that fails the policy (length, complexity, or matches a previous password), **when** I submit, **then** I see which requirement failed and the password is not changed.
- [ ] **Given** my password is successfully reset, **when** the change completes, **then** the reset link is invalidated.

---

### US-05: Sign out other sessions after password reset
**Labels:** `backend` `API` `security` `must-have`
**Points:** 3
**Dependencies:** US-04

**User story:** As a user who has reset their password, I want all other active sessions signed out so that anyone who had access with my old password loses access.

**Acceptance criteria:**
- [ ] **Given** I am signed in on three devices, **when** I complete a password reset, **then** all three sessions are terminated.
- [ ] **Given** my password is reset, **when** I sign in with the new password, **then** a new session is created successfully.
- [ ] **Given** a previously active session is terminated, **when** its owner tries to use it, **then** they are redirected to sign in.

---

## Theme 3: Two-Factor Authentication

### US-06: Enable two-factor authentication with an authenticator app
**Labels:** `backend` `frontend` `API` `security` `must-have`
**Points:** 5
**Dependencies:** US-01

**User story:** As a security-conscious user, I want to turn on two-factor authentication using an authenticator app so that signing in requires a second factor.

**Acceptance criteria:**
- [ ] **Given** I am signed in and 2FA is off, **when** I start setup from Security settings, **then** I see a QR code and a text key for my authenticator app.
- [ ] **Given** I scan the QR code, **when** I enter the 6-digit code shown in my app, **then** 2FA is enabled and I see a confirmation message.
- [ ] **Given** I enter an incorrect or expired code during setup, **when** I submit, **then** I see "Code is incorrect" and 2FA remains off.
- [ ] **Given** 2FA is enabled, **when** I view Security settings, **then** I see the status "On" and an option to disable it that requires my password and a current code.

---

### US-07: Enter a one-time code at sign-in
**Labels:** `backend` `frontend` `API` `security` `must-have`
**Points:** 5
**Dependencies:** US-01, US-06

**User story:** As a user with two-factor authentication enabled, I want to enter a one-time code after my password so that my account stays protected even if my password is compromised.

**Acceptance criteria:**
- [ ] **Given** 2FA is enabled and I enter a correct email and password, **when** I submit, **then** I am prompted for a 6-digit code before a session is created.
- [ ] **Given** I enter a valid code, **when** I submit, **then** I am signed in.
- [ ] **Given** I enter an invalid code 5 times in a row, **when** I attempt again, **then** the sign-in flow locks for 15 minutes, consistent with US-02.
- [ ] **Given** I have already used a code within its 30-second window, **when** I try to reuse it, **then** it is rejected.

---

### US-08: Download recovery codes for two-factor authentication
**Labels:** `backend` `frontend` `API` `security` `must-have`
**Points:** 5
**Dependencies:** US-06, US-07

**User story:** As a user with two-factor authentication enabled, I want to download one-time recovery codes so that I can still sign in if I lose my authenticator device.

**Acceptance criteria:**
- [ ] **Given** I complete 2FA setup, **when** setup finishes, **then** I am shown 10 single-use recovery codes and must acknowledge saving them before continuing.
- [ ] **Given** I am viewing recovery codes, **when** I choose download, **then** I receive a plain-text file containing all 10 codes.
- [ ] **Given** I am at the 2FA prompt during sign-in, **when** I enter an unused recovery code, **then** I am signed in and that code is marked as used.
- [ ] **Given** I regenerate my recovery codes, **when** the new set is created, **then** all previous codes are invalidated.

---

## Open Questions for Refinement

1. **Is SMS-based 2FA or passkey support in scope for this epic?** The stories assume authenticator-app TOTP only. Adding SMS or passkeys would add roughly 5 to 8 points per method.
2. **Should users be able to "trust this device" to skip 2FA for a set period?** This is a common request and would be a separate story (about 3 points).