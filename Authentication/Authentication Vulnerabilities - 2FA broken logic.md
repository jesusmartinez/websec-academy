## Authentication Vulnerabilities - 2FA broken logic

### Steps
1. `POST /login` with username ans password after entering, it does `302` to
2. `GET  /login2` where **2FA code** is requested, this is sent to email
3. `POST /login2` along with the **2FA code** for a successful login 

### Common broken login
- `GET /login2` requires two params:
	1. `verify = username`
	2. `session = key`

	However it accepts a valid request if only `verify` is passed.
	
	If `GET /login2` request is sent with a victim's username, it returns a valid 302 indicating that victim's 2FA code was emailed

- `POST /login2` requires also two params:
	1. `verify = username`
	2. `session = key`

	Again it also accepts a valid request if only `verify` is passed.
	
	User is not required to be logged in as in **Step 1** in order to access `/login2`

- `POST /login2` is not protected against brute force attacks. Because:
	- It accepts unlimited number of requests until a valid victim's **2FA** is accepted.
	- An attacker doesn't have to now victim's email address.


### Attack
1. `GET /login2` with `verify=carlos`, to generate a **2FA code** in the server
2. Brute force `POST /login2` by sending multiple **2FA codes**.