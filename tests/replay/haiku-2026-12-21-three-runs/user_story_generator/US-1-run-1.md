# Account Security Backlog

**Assumptions:** Email and password are the only primary credentials. Two-factor authentication (2FA) uses time-based one-time passwords (TOTP) from an authenticator app. SMS codes are out of scope for this batch.

## Theme 1: Sign-in

### Story 1.1: Sign in with email and password
**User story:** As a registered user, I want to sign in with my email address and password so that I can access my account securely.

**Acceptance criteria**
- [ ] Given I am on the sign-in page, when I enter a valid email and password, then I am signed in and redirected to my dashboard.
- [ ] Given I enter an unregistered email or wrong password, when I submit, then I see a generic "Invalid email or password" message that does not reveal which field was wrong.
- [ ] Given I enter a malformed email, when I leave the field, then I see an inline validation error before submitting.
- [ ] Given I fail to sign in 5 times within 15 minutes, when I try again, then I am temporarily locked out for 15 minutes and see a message explaining why.
- [ ] Given I am signed in, when I close the browser and reopen it within my session lifetime, then I remain signed in.
- [ ] Passwords are never displayed in plain text and are never written to logs.

**Story points:** 5
**Dependencies:** None
**Labels:** `frontend`, `backend`, `API`, `security`, `auth`

## Theme 2: Password recovery

### Story 2.1: Request a password reset email
**User story:** As a user who forgot my password, I want to request a reset link by email so that I can regain access to my account.

**Acceptance criteria**
- [ ] Given I am on the "Forgot password" page, when I enter a registered email, then I see a confirmation message ("If an account exists, we've sent a reset link").
- [ ] Given I enter an unregistered email, when I submit, then I see the same confirmation message and no email is sent (no account enumeration).
- [ ] Given a reset is requested, when the email is sent, then it contains a single-use link that expires after 30 minutes.
- [ ] Given I request resets more than 3 times in 1 hour for the same account, when I submit again, then the request is throttled and no additional email is sent.
- [ ] The reset link contains a high-entropy token. Only a hash of the token is stored.

**Story points:** 5
**Dependencies:** Email delivery service (transactional email provider) configured
**Labels:** `frontend`, `backend`, `API`, `email`, `security`

### Story 2.2: Set a new password from the reset link
**User story:** As a user who received a reset link, I want to set a new password so that I can sign in again.

**Acceptance criteria**
- [ ] Given I open a valid reset link, when I enter a new password that meets the password policy and matches the confirmation field, then my password is updated and I am asked to sign in.
- [ ] Given I open an expired or already-used link, when the page loads, then I see an "expired or invalid link" message with an option to request a new one.
- [ ] Given my password is reset, when the change is saved, then all existing sessions for that account are signed out and the reset token is invalidated.
- [ ] Given I enter a password that violates the policy or is on the breached-password list, when I submit, then I see a specific error and the password is not changed.
- [ ] Given the password is changed, when the change completes, then I receive a notification email to the account address.

**Story points:** 5
**Dependencies:** Story 2.1
**Labels:** `frontend`, `backend`, `API`, `email`, `security`

## Theme 3: Two-factor authentication

### Story 3.1: Enable two-factor authentication with an authenticator app
**User story:** As a security-conscious user, I want to turn on 2FA with an authenticator app so that my account stays protected if my password is compromised.

**Acceptance criteria**
- [ ] Given I am signed in, when I open Security settings and choose "Enable 2FA," then I see a QR code and a text key for my authenticator app.
- [ ] Given I scan the code, when I enter the 6-digit code shown in my app, then 2FA is enabled on my account.
- [ ] Given I enter an incorrect or expired code, when I submit, then 2FA stays disabled and I see an error with a retry option.
- [ ] Given 2FA is enabled, when I view Security settings, then I see its status and an option to disable it, which requires my password and a current code.
- [ ] Given I am setting up 2FA, when I abandon the flow before verifying, then no 2FA secret is active on my account.
- [ ] The TOTP secret is encrypted at rest.

**Story points:** 5 (tool estimate; see note below)
**Dependencies:** Story 1.1
**Labels:** `frontend`, `backend`, `API`, `security`, `auth`

### Story 3.2: Enter a one-time code at sign-in
**User story:** As a user with 2FA enabled, I want to enter a one-time code after my password so that signing in requires a second proof of identity.

**Acceptance criteria**
- [ ] Given 2FA is enabled and I submit a correct email and password, when the password is accepted, then I am shown a prompt for a 6-digit code before I am signed in.
- [ ] Given I enter a valid current code, when I submit, then I am signed in.
- [ ] Given I enter an invalid code 5 times, when I try again, then the attempt is locked for 15 minutes.
- [ ] Given a code has been used, when it is submitted again within its validity window, then it is rejected (replay protection).
- [ ] Given I have not completed the 2FA step, when I try to access an account page directly, then I am redirected to the 2FA prompt.

**Story points:** 5
**Dependencies:** Story 1.1, Story 3.1
**Labels:** `frontend`, `backend`, `API`, `security`, `auth`

### Story 3.3: Get and use single-use recovery codes
**User story:** As a user with 2FA enabled, I want single-use recovery codes so that I can still access my account if I lose my authenticator device.

**Acceptance criteria**
- [ ] Given I finish enabling 2FA, when setup completes, then I am shown 10 recovery codes and prompted to download or copy them.
- [ ] Given I signed in with a recovery code, when I submit it, then I am signed in and that code can't be used again.
- [ ] Given I choose "Regenerate recovery codes," when I confirm with my password, then the old codes are invalidated and 10 new codes are shown.
- [ ] Recovery codes are stored hashed, and I cannot view them again after leaving the page.
- [ ] Given I use my last unused recovery code, when I sign in, then I see a prompt to generate new codes.

**Story points:** 5 (tool estimate; see note below)
**Dependencies:** Story 3.1
**Labels:** `frontend`, `backend`, `API`, `security`, `auth`

---

## Story point summary

| # | Story | Points |
|---|-------|--------|
| 1.1 | Sign in with email and password | 5 |
| 2.1 | Request a password reset email | 5 |
| 2.2 | Set a new password from the reset link | 5 |
| 3.1 | Enable 2FA with an authenticator app | 5 |
| 3.2 | Enter a one-time code at sign-in | 5 |
| 3.3 | Get and use single-use recovery codes | 5 |
| | **Total** | **30** |

**Note on estimates:** The estimator gave every story 5 points because it only sees criteria count and UI/API flags, so it can't tell a simple form from TOTP enrollment with encrypted secrets. Treat the 5s as a placeholder. I'd expect Story 3.1 to be the largest (possibly 8) because of TOTP enrollment and secret encryption, and Story 3.3 to be smaller (possibly 3). Confirm during refinement.

## Suggested sequence
1. Story 1.1 (sign-in) and Story 2.1 (reset request) can run in parallel.
2. Story 2.2 follows Story 2.1.
3. Story 3.1 follows Story 1.1.
4. Stories 3.2 and 3.3 follow Story 3.1.

## Open questions for the team
- Is email/password sign-in already live, or is this new? If it exists, Story 1.1 should be scoped to the security changes only (lockout, generic errors).
- Should 2FA be mandatory for admins or optional for everyone?