# Account Security Backlog

**Assumptions:** Email plus password is the primary login. 2FA uses time-based authenticator apps (TOTP) with recovery codes, not SMS. Password policy is a minimum of 12 characters. Lockout and rate-limit thresholds are starting values to confirm with security.

**Story point note:** The estimation tool returned 5 for all seven stories because it scores on AC count and UI/API flags, which don't separate them. I've kept the tool's value as the baseline and added a judgment-based suggestion where the work clearly differs. Treat these as proposals for refinement.

---

## Theme 1: Sign-In

### ACCT-101: Sign in with email and password
**User story:** As a registered user, I want to sign in with my email and password so that I can access my account securely.

**Acceptance criteria:**
- [ ] **Given** I enter a valid email and correct password, **when** I submit, **then** I'm redirected to my dashboard.
- [ ] **Given** I enter an incorrect email or password, **when** I submit, **then** I see "Email or password is incorrect" and neither field is named specifically.
- [ ] **Given** I enter a malformed email, **when** I leave the field, **then** I see inline validation before submitting.
- [ ] **Given** I enter 5 failed attempts within 15 minutes, **when** I try again, **then** sign-in is locked for 15 minutes and I receive a notification email.
- [ ] **Given** I'm typing my password, **when** I select the show/hide toggle, **then** the password becomes visible or masked again.

**Story points:** 5 (tool estimate)
**Dependencies:** None
**Labels:** `frontend`, `backend`, `API`, `auth`, `security`

---

### ACCT-102: Sign out and expire inactive sessions
**User story:** As a signed-in user, I want my session to expire after inactivity and to be able to sign out everywhere so that no one else can use my account on a shared device.

**Acceptance criteria:**
- [ ] **Given** I've been inactive for 30 minutes, **when** I next interact with the app, **then** I'm asked to sign in again.
- [ ] **Given** I click "Sign out," **when** the action completes, **then** my session token is invalidated server-side.
- [ ] **Given** I'm signed in on multiple devices, **when** I choose "Sign out of all devices," **then** all other sessions are terminated.
- [ ] **Given** my session has expired, **when** I return to a protected page, **then** I'm redirected to sign-in and returned to that page afterward.

**Story points:** 5 (tool estimate)
**Dependencies:** ACCT-101
**Labels:** `frontend`, `backend`, `API`, `auth`, `security`

---

## Theme 2: Password Recovery

### ACCT-201: Request a password reset link
**User story:** As a user who forgot my password, I want to request a reset link by email so that I can regain access to my account.

**Acceptance criteria:**
- [ ] **Given** I enter a registered email, **when** I submit the request, **then** I receive an email with a single-use reset link valid for 30 minutes.
- [ ] **Given** I enter an unregistered email, **when** I submit the request, **then** I see the same confirmation message as for a registered email and no email is sent.
- [ ] **Given** I've requested 3 resets for the same email within an hour, **when** I request again, **then** the request is blocked and I'm told to try later.
- [ ] **Given** I receive the email, **when** I open it, **then** the link goes to the reset page and does not expose my password or account details.

**Story points:** 5 (tool estimate)
**Dependencies:** ACCT-101 (shared account and email infrastructure)
**Labels:** `frontend`, `backend`, `API`, `email`, `security`

---

### ACCT-202: Set a new password from a reset link
**User story:** As a user with a valid reset link, I want to set a new password so that I can sign in again.

**Acceptance criteria:**
- [ ] **Given** I open a valid, unused, unexpired link, **when** I enter a password that meets policy (12+ characters, not a common password, not my previous password), **then** my password is updated.
- [ ] **Given** my password is updated, **when** the change completes, **then** the reset link is invalidated and all existing sessions are revoked.
- [ ] **Given** the link is expired or already used, **when** I open it, **then** I see an error with an option to request a new link.
- [ ] **Given** my password fails policy, **when** I submit, **then** I see which rules failed and my password is not changed.
- [ ] **Given** my password was reset and 2FA is enabled, **when** I next sign in, **then** I'm still required to complete the 2FA challenge.
- [ ] **Given** my password was changed, **when** the change completes, **then** I receive a confirmation email.

**Story points:** 5 (tool estimate)
**Dependencies:** ACCT-201, ACCT-101
**Labels:** `frontend`, `backend`, `API`, `email`, `security`

---

## Theme 3: Two-Factor Authentication

### ACCT-301: Turn on two-factor authentication
**User story:** As a signed-in user, I want to turn on two-factor authentication with an authenticator app so that my account stays protected if my password is compromised.

**Acceptance criteria:**
- [ ] **Given** I'm in Security settings with 2FA off, **when** I select "Enable 2FA," **then** I see a QR code and a manual setup key.
- [ ] **Given** I enter the correct 6-digit code from my app, **when** I submit, **then** 2FA is enabled and 10 single-use recovery codes are shown.
- [ ] **Given** I enter an incorrect code, **when** I submit, **then** I see an error and 2FA is not enabled.
- [ ] **Given** I leave the setup without verifying a code, **when** I return, **then** 2FA is still off and no setup is stored as active.
- [ ] **Given** recovery codes are displayed, **when** I leave that screen, **then** codes can no longer be viewed, only regenerated (see ACCT-303). I can copy or download them before leaving.

**Story points:** 5 (tool estimate). **Suggested: 8.** Enrollment involves secret generation, QR rendering, verification, and recovery-code issuance, which is more than a typical 5-point story.
**Dependencies:** ACCT-101
**Labels:** `frontend`, `backend`, `API`, `security`, `UX`

---

### ACCT-302: Complete the 2FA challenge at sign-in
**User story:** As a user with 2FA enabled, I want to enter a one-time code after my password so that only I can access my account.

**Acceptance criteria:**
- [ ] **Given** I enter a correct password and 2FA is enabled, **when** the password is accepted, **then** I'm prompted for a 6-digit code before reaching my account.
- [ ] **Given** I enter the current valid code, **when** I submit, **then** I'm signed in.
- [ ] **Given** I enter a code from one time step before or after the current one, **when** I submit, **then** it's accepted to allow for clock drift.
- [ ] **Given** I enter a recovery code, **when** I submit, **then** I'm signed in, that code can't be used again, and I'm told how many remain.
- [ ] **Given** I enter 5 wrong codes, **when** the limit is reached, **then** the challenge locks for 15 minutes and I must restart sign-in.

**Story points:** 5 (tool estimate). **Suggested: 5.**
**Dependencies:** ACCT-101, ACCT-301
**Labels:** `frontend`, `backend`, `API`, `auth`, `security`

---

### ACCT-303: Regenerate recovery codes or disable 2FA
**User story:** As a user with 2FA enabled, I want to regenerate my recovery codes or disable 2FA after re-entering my password so that I can recover from a lost device without being locked out.

**Acceptance criteria:**
- [ ] **Given** I'm in Security settings with 2FA on, **when** I choose "Regenerate recovery codes" and re-enter my password, **then** new codes are shown and all previous codes are invalidated.
- [ ] **Given** I choose "Disable 2FA" and re-enter my password plus a valid 2FA code, **when** I confirm, **then** 2FA is turned off.
- [ ] **Given** I enter the wrong password, **when** I submit either action, **then** the action is blocked.
- [ ] **Given** 2FA is changed or disabled, **when** the change completes, **then** I receive a notification email.

**Story points:** 5 (tool estimate). **Suggested: 3.** Mostly reuses the re-authentication and code-generation logic from ACCT-301 and ACCT-302.
**Dependencies:** ACCT-301, ACCT-302
**Labels:** `frontend`, `backend`, `API`, `security`, `UX`

---

## Summary

| ID | Story | Theme | Points (tool / suggested) | Depends on |
|---|---|---|---|---|
| ACCT-101 | Sign in with email and password | Sign-In | 5 / 5 | None |
| ACCT-102 | Sign out and expire sessions | Sign-In | 5 / 5 | ACCT-101 |
| ACCT-201 | Request a password reset link | Password Recovery | 5 / 5 | ACCT-101 |
| ACCT-202 | Set a new password from reset link | Password Recovery | 5 / 5 | ACCT-201 |
| ACCT-301 | Turn on 2FA | 2FA | 5 / **8** | ACCT-101 |
| ACCT-302 | Complete 2FA challenge at sign-in | 2FA | 5 / 5 | ACCT-301 |
| ACCT-303 | Regenerate recovery codes or disable 2FA | 2FA | 5 / **3** | ACCT-301, ACCT-302 |

**Total (suggested):** 36 points

---

**Questions before refinement:**
1. Should users be able to mark a device as "trusted" to skip 2FA for a set period? This would add a story and affect ACCT-302.
2. Are there compliance requirements (e.g., SOC 2, HIPAA) that change the lockout thresholds, session timeout, or password policy above?