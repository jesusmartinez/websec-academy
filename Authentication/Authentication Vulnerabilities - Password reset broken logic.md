## Authentication Vulnerabilities - Password reset broken logic

The website allows password reset.

### Steps
1. When user forgets password, submit `<form>` where username is entered
2. User receives a URL to reset password. That URL contains a unique `token` to validate
	- Hacker can't crack the token, nor is insecure
3. User visits the URL. It displays a `<form>`
	- After user enters new password twice. It sends a `POST` request

### Vulnerability
In **Step 3** the `POST` request contains the username to reset the password from.

### Attack
1. Attacker tries to reset its own password
2. When entering the new password in the `POST` request:
	- Intercept the request before it leaves
	- Change the username to the victim's
3. `<form>` is submitted with victim's username which will be reset.
