### Story 1: Sign in
As a registered user, I want to sign in with my email and password so that I can reach my account.
- Given a valid email and password, when I submit, then I land on my dashboard.
- Given a wrong password, when I submit, then I see an error and stay on the sign-in page.
- Given five failed attempts, when I try again, then I must wait before retrying.
Story points: 3

### Story 2: Reset a forgotten password
As a user who forgot my password, I want to reset it by email so that I can get back into my account.
- Given a registered email, when I request a reset, then I receive a link.
- Given a used or expired link, when I open it, then I am asked to request a new one.
- Given a new password that meets the rules, when I save it, then I can sign in with it.
Story points: 5

### Story 3: Turn on two-factor authentication
As a security-minded user, I want to turn on two-factor authentication so that a stolen password is not enough to get in.
- Given I am signed in, when I scan the QR code and enter a valid code, then two-factor is on.
- Given two-factor is on, when I sign in, then I am asked for a code.
- Given I lose my phone, when I use a backup code, then I can sign in once.
Story points: 8
