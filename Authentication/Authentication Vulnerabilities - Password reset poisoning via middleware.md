## Authentication Vulnerabilities - Password reset poisoning via middleware

The website allows password reset.

### Steps
1. When user forgets password, submits a `POST` `<form>` where username is entered
2. User receives a URL to reset password. That URL contains a unique `password-token` to validate user who is reseting the password
3. User visits the URL. It displays a `<form>`
	- After user enter new password twice. It sends a `POST` request along with the `password-token` that was issued by the server

### Vulnerability
The `POST` `<form>` in **Step 1** to trigger password reset link, accepts `X-Forwarded-Host` as the header
This can be an **attacker host** that will be used to forward all requests to victim as middleware.

### Attack
1. Attacker tries to reset carlos (victim) password, but it sets the header
	
`X-Forwarded-Host: exploit-0a2a00de04f5e6d580c6fc9c01f60083.exploit-server.net`

Notice that no `https` is added 

2. Carlos will click the reset password link, but link will contain the attacker's url
3. Attacker sees the victim's `password-token`
4. Attacker sends a `POST` request to reset password. As in **Step 3**. In order to succeed the atacker appends the `password-token` he's able to see in the logs of his server.