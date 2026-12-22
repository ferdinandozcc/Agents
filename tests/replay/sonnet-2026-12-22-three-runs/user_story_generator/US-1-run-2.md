# Epic: Account Security
Total: 9 stories, 43 points

**Assumptions (please confirm or correct):**
1. Accounts already exist, so registration is out of scope.
2. 2FA uses an authenticator app (TOTP). SMS and email codes are out of scope.
3. 2FA is optional and users opt in. It is not mandatory.

**Questions that could change the scope:**
- Do you need "remember this device for 30 days" on 2FA?
- Should admins be able to enforce 2FA for all users?

---

## Theme 1: Email Sign-In

### 1.1 Sign in with email and password
**User story:** As a registered user, I want to sign in with my email and password so that I can access my account securely.

**Acceptance criteria**
- **Given** valid credentials, **when** I submit the sign-in form, **then** I'm authenticated and taken to my dashboard.
- **Given** an incorrect email or password, **when** I submit, **then** I see a generic "Email or password is incorrect" message that doesn't reveal which field was wrong.
- **Given** an empty or badly formatted email, **when** I submit, **then** I see inline validation and no request is sent.
- **Given** I'm typing my password, **when** I use the show/hide toggle, **then** the password is revealed or masked.
- **Given** sign-in succeeds, **then** a secure session is created, with an HttpOnly and Secure cookie or token.

**Points:** 5
**Dependencies:** None
**Labels:** `frontend` `backend` `API` `auth`

### 1.2 Rate-limit and lock out repeated failed sign-ins
**User story:** As an account owner, I want repeated failed sign-in attempts to be rate-limited or temporarily locked so that attackers can't brute-force my password.

**Acceptance criteria**
- **Given** 5 consecutive failed attempts, **when** I try again, **then** sign-in is blocked for 15 minutes and I see a message saying so.
- **Given** an account is locked, **when** the lock starts, **then** the owner gets an email notification.
- **Given** the lock period expires, **when** I sign in with correct credentials, **then** I'm authenticated and the failure counter resets.
- **Given** a successful sign-in, **then** the failed-attempt counter resets to 0.

**Points:** 5
**Dependencies:** 1.1
**Labels:** `backend` `security` `API`

---

## Theme 2: Password Reset

### 2.1 Request a password reset link
**User story:** As a user who forgot my password, I want to request a reset link by email so that I can regain access to my account.

**Acceptance criteria**
- **Given** I'm on the sign-in page, **when** I click "Forgot password?", **then** I see a form asking for my email.
- **Given** I submit any well-formed email, **then** I see the same confirmation ("If an account exists, we've sent a link") whether or not the account exists.
- **Given** the email belongs to an account, **then** a single-use reset link that expires in 30 minutes is emailed to it.
- **Given** I request another link, **then** earlier links are invalidated.
- **Given** more than 3 requests per hour for one email, **then** further requests are throttled with no email sent.

**Points:** 5
**Dependencies:** Transactional email service
**Labels:** `frontend` `backend` `API` `email`

### 2.2 Set a new password from the reset link
**User story:** As a user with a reset link, I want to set a new password so that I can sign in again.

**Acceptance criteria**
- **Given** a valid link, **when** I open it, **then** I see a form with new-password and confirm-password fields.
- **Given** the passwords don't match or break the password policy (minimum 12 characters), **when** I submit, **then** I see clear inline errors.
- **Given** the passwords are valid, **when** I submit, **then** my password is updated and the link can't be reused.
- **Given** an expired, used, or invalid link, **when** I open it, **then** I see an error with a way to request a new link.
- **Given** the password was reset, **then** all existing sessions are signed out.
- **Given** the reset succeeds, **then** I'm redirected to sign-in with a success message.

**Points:** 5
**Dependencies:** 2.1
**Labels:** `frontend` `backend` `API` `security`

### 2.3 Notify the user when their password changes
**User story:** As an account owner, I want an email notification when my password is changed so that I can detect unauthorized changes.

**Acceptance criteria**
- **Given** my password is changed through reset or settings, **then** I receive an email within 1 minute.
- **Given** the email, **then** it includes the time, approximate location or device, and a "This wasn't me" link to secure my account.
- **Given** the email, **then** it never contains the password itself.

**Points:** 3
**Dependencies:** 2.2
**Labels:** `backend` `email` `security`

---

## Theme 3: Two-Factor Authentication (2FA)

### 3.1 Enable 2FA with an authenticator app
**User story:** As a user, I want to enable two-factor authentication with an authenticator app so that my account is protected even if my password is compromised.

**Acceptance criteria**
- **Given** I'm in Security Settings, **when** I choose "Enable 2FA", **then** I'm asked to re-enter my password.
- **Given** I've re-entered my password, **then** I see a QR code and a manual setup key.
- **Given** I enter a valid 6-digit code from my app, **then** 2FA is activated and I'm shown my recovery codes (see 3.3).
- **Given** I enter an invalid or expired code, **then** I see an error and 2FA stays off.
- **Given** I leave the setup midway, **then** 2FA is not activated and the secret is discarded.
- **Given** 2FA is activated, **then** I get a confirmation email.

**Points:** 5
**Dependencies:** 1.1
**Labels:** `frontend` `backend` `API` `security`

### 3.2 Verify a 2FA code at sign-in
**User story:** As a user with 2FA enabled, I want to enter a one-time code when signing in so that only I can access my account.

**Acceptance criteria**
- **Given** I have 2FA enabled and enter valid credentials, **then** I'm prompted for a 6-digit code before a session is created.
- **Given** I enter a valid code, **then** I'm signed in.
- **Given** I enter an invalid code, **then** I see an error and can retry.
- **Given** 5 failed code attempts, **then** the sign-in attempt is invalidated and I must start over.
- **Given** a code was already used, **then** it can't be reused.

**Points:** 5
**Dependencies:** 3.1
**Labels:** `frontend` `backend` `API` `security`

### 3.3 Recovery codes for lost devices
**User story:** As a user with 2FA enabled, I want single-use recovery codes so that I can still access my account if I lose my authenticator device.

**Acceptance criteria**
- **Given** I activate 2FA, **then** I'm shown 10 single-use recovery codes with options to copy, download, or print.
- **Given** I'm at the 2FA prompt, **when** I choose "Use a recovery code" and enter a valid one, **then** I'm signed in and that code is consumed.
- **Given** a recovery code was used, **then** it can't be used again.
- **Given** I regenerate codes in settings after re-authenticating, **then** the old codes are invalidated.
- **Given** codes are stored, **then** they're stored hashed and not retrievable later.

**Points:** 5
**Dependencies:** 3.1, 3.2
**Labels:** `frontend` `backend` `API` `security`

### 3.4 Turn off 2FA
**User story:** As a user with 2FA enabled, I want to turn it off after re-verifying my identity so that I can manage my security settings.

**Acceptance criteria**
- **Given** I'm in Security Settings, **when** I choose "Disable 2FA", **then** I must enter my password and a valid 2FA or recovery code.
- **Given** verification succeeds, **then** 2FA is disabled and the stored secret and recovery codes are deleted.
- **Given** verification fails, **then** 2FA stays on and I see an error.
- **Given** 2FA is disabled, **then** I get a confirmation email.

**Points:** 5
**Dependencies:** 3.1
**Labels:** `frontend` `backend` `API` `security`

---

## Out of scope (candidates for later)
- SMS or email one-time codes, and passkeys.
- "Remember this device" for 2FA.
- Admin-enforced 2FA.
- Account recovery when both the device and recovery codes are lost. This needs a support process, so I'd suggest a separate story.

**Suggested sprint order:** 1.1 → 2.1 → 2.2 → 3.1 → 3.2 → 3.3, then 1.2, 2.3 and 3.4.