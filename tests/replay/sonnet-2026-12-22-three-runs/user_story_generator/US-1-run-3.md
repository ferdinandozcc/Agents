# Account Security Backlog

**Assumptions** (tell me if any are wrong and I'll revise):
- Sign-in uses email and password, and accounts already exist.
- 2FA uses an authenticator app (TOTP) with recovery codes. SMS is out of scope.
- 2FA is optional, not mandatory.

**Questions for you:**
1. Do you need SMS or email as a 2FA method, or is TOTP enough for v1?
2. Should sign-in with a social or SSO provider be included? I've left it out.

---

## Theme 1: Email Sign-In

### Story 1.1: Sign in with email and password
**User story:** As a registered user, I want to sign in with my email and password so that I can securely access my account.

**Acceptance criteria**
- **Given** valid credentials, **when** I submit the sign-in form, **then** I'm authenticated and taken to my dashboard.
- **Given** an incorrect email or password, **when** I submit, **then** I see a generic "Email or password is incorrect" message that doesn't reveal which one was wrong.
- **Given** an empty or malformed email, **when** I submit, **then** I see inline validation and no request is sent.
- **Given** I'm signing in, **when** the password field is shown, **then** it's masked and has a show/hide toggle.
- **Given** a successful sign-in, **when** the session is created, **then** it uses a secure, HTTP-only cookie or token with a defined expiry.

**Estimate:** 5 points
**Dependencies:** None
**Labels:** `frontend` `backend` `API` `auth`

### Story 1.2: Rate-limit and lock out repeated failed sign-ins
**User story:** As an account owner, I want repeated failed sign-in attempts to be throttled or temporarily locked so that attackers can't brute-force my password.

**Acceptance criteria**
- **Given** 5 consecutive failed attempts for an account, **when** I try again, **then** sign-in is blocked for a defined cooldown (e.g. 15 minutes).
- **Given** a locked account, **when** I try to sign in, **then** I see a message explaining the temporary lock and a link to reset my password.
- **Given** a lockout occurs, **when** it triggers, **then** the account owner gets a notification email.
- **Given** the cooldown expires or a successful sign-in occurs, **when** the counter is checked, **then** the failed-attempt count resets.

**Estimate:** 5 points
**Dependencies:** Story 1.1
**Labels:** `backend` `API` `security`

---

## Theme 2: Password Reset

### Story 2.1: Request a password reset link
**User story:** As a user who forgot my password, I want to request a reset link by email so that I can regain access to my account.

**Acceptance criteria**
- **Given** I'm on the sign-in page, **when** I click "Forgot password?", **then** I'm taken to a form asking for my email.
- **Given** I submit any well-formed email, **when** the request completes, **then** I see the same confirmation message whether or not an account exists, which prevents account enumeration.
- **Given** the email belongs to an account, **when** I submit, **then** a single-use reset link that expires in 30 minutes is emailed to me.
- **Given** I request multiple resets, **when** a new link is issued, **then** earlier links are invalidated.
- **Given** reset requests are made repeatedly, **when** a limit is exceeded, **then** further requests are throttled.

**Estimate:** 5 points
**Dependencies:** Transactional email service
**Labels:** `frontend` `backend` `API` `email` `security`

### Story 2.2: Set a new password via the reset link
**User story:** As a user with a reset link, I want to set a new password so that I can sign in again and keep my account secure.

**Acceptance criteria**
- **Given** a valid, unexpired link, **when** I open it, **then** I see a form to enter and confirm a new password.
- **Given** an expired, used, or invalid link, **when** I open it, **then** I see a clear error and an option to request a new link.
- **Given** a new password that fails the password policy, **when** I submit, **then** I see which requirements aren't met.
- **Given** a valid new password, **when** I submit, **then** it's saved, the link is invalidated, and I'm redirected to sign in.
- **Given** the password was changed, **when** it saves, **then** all existing sessions are signed out.
- **Given** the password was changed, **when** it saves, **then** I receive a confirmation email saying my password was changed.

**Estimate:** 5 points
**Dependencies:** Story 2.1
**Labels:** `frontend` `backend` `API` `email` `security`

---

## Theme 3: Two-Factor Authentication (2FA)

### Story 3.1: Enable 2FA with an authenticator app
**User story:** As a security-conscious user, I want to enable two-factor authentication with an authenticator app so that my account is protected even if my password is compromised.

**Acceptance criteria**
- **Given** I'm signed in, **when** I open Security Settings, **then** I see the 2FA status and an "Enable 2FA" option.
- **Given** I start setup, **when** I re-enter my password, **then** I'm shown a QR code and a manual setup key.
- **Given** I've scanned the code, **when** I enter a valid 6-digit code, **then** 2FA is activated and I see a confirmation.
- **Given** I enter an invalid or expired code, **when** I submit, **then** I see an error and 2FA is not activated.
- **Given** I abandon setup partway, **when** I return, **then** 2FA remains off and a new secret is generated.
- **Given** 2FA is activated, **when** it saves, **then** I receive a notification email.

**Estimate:** 5 points
**Dependencies:** Story 1.1
**Labels:** `frontend` `backend` `API` `security`

### Story 3.2: Receive and save recovery codes
**User story:** As a user with 2FA enabled, I want one-time recovery codes so that I can still access my account if I lose my device.

**Acceptance criteria**
- **Given** I've just activated 2FA, **when** setup completes, **then** I see 10 single-use recovery codes.
- **Given** the codes are displayed, **when** I view them, **then** I can copy or download them.
- **Given** I try to finish setup, **when** I haven't confirmed that I saved the codes, **then** I'm asked to acknowledge it first.
- **Given** the codes are stored, **when** they're saved, **then** they're hashed and can't be shown again after this screen.
- **Given** I use a recovery code, **when** it's accepted, **then** it's marked as used and can't be reused.

**Estimate:** 5 points
**Dependencies:** Story 3.1
**Labels:** `frontend` `backend` `API` `security`

### Story 3.3: Complete 2FA challenge at sign-in
**User story:** As a user with 2FA enabled, I want to enter a verification code (or a recovery code) after my password so that only I can access my account.

**Acceptance criteria**
- **Given** 2FA is enabled and I enter correct credentials, **when** I submit, **then** I'm prompted for a verification code before a session is created.
- **Given** a valid 6-digit code, **when** I submit, **then** I'm signed in.
- **Given** an invalid code, **when** I submit, **then** I see an error and can retry, subject to rate limiting.
- **Given** I've lost my device, **when** I choose "Use a recovery code", **then** I can sign in with an unused code.
- **Given** I'm on the challenge screen, **when** 10 minutes pass, **then** the pending sign-in expires and I return to the sign-in page.
- **Given** I sign in on a device, **when** I complete the challenge, **then** the same code can't be replayed.

**Estimate:** 5 points
**Dependencies:** Stories 1.1, 3.1, 3.2
**Labels:** `frontend` `backend` `API` `auth` `security`

### Story 3.4: Disable 2FA or regenerate recovery codes
**User story:** As a user with 2FA enabled, I want to turn off 2FA or regenerate recovery codes after re-verifying my identity so that I control my security settings.

**Acceptance criteria**
- **Given** I'm in Security Settings, **when** I choose "Disable 2FA", **then** I must enter my password and a current 2FA code.
- **Given** I verify successfully, **when** I confirm, **then** 2FA is turned off and the secret and recovery codes are deleted.
- **Given** I choose "Regenerate recovery codes" and verify, **when** new codes are issued, **then** all old codes are invalidated.
- **Given** either action completes, **when** it saves, **then** I receive a notification email.
- **Given** verification fails, **when** I submit, **then** no changes are made and I see an error.

**Estimate:** 5 points
**Dependencies:** Stories 3.1, 3.2
**Labels:** `frontend` `backend` `API` `security`

---

## Summary

| # | Story | Points |
|---|-------|--------|
| 1.1 | Sign in with email and password | 5 |
| 1.2 | Rate-limit and lock out failed sign-ins | 5 |
| 2.1 | Request a password reset link | 5 |
| 2.2 | Set a new password via reset link | 5 |
| 3.1 | Enable 2FA with an authenticator app | 5 |
| 3.2 | Receive and save recovery codes | 5 |
| 3.3 | Complete 2FA challenge at sign-in | 5 |
| 3.4 | Disable 2FA or regenerate recovery codes | 5 |
| | **Total** | **40** |

**Notes**
- The estimator returned 5 points for every story, so treat these as placeholders. In refinement, I'd expect 1.2 and 3.4 to come in smaller, and 3.3 and 2.2 to come in larger because of the session and edge-case handling.
- Suggested build order is Theme 1, then Theme 2 (which can run in parallel), then Theme 3.
- Before a security review, confirm the password policy, session lifetime, and lockout thresholds. The values above are defaults I picked.