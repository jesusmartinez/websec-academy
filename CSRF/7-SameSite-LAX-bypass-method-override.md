## Lab: SameSite Lax bypass via method override

### Vulnerability

The application relies on `SameSite=Lax` cookies for `CSRF` protection but accepts state-changing requests through an HTTP method override.

### Analysis

`SameSite=Lax` allows cookies to be sent on cross-site **top-level** `GET` requests. This is called a **Lax bypass** because the attacker abuses behavior permitted by the **Lax** policy by making the application treat a state-changing request as a `GET` when in reality is performing `POST` requests.

Observe that when `/login`, the Session cookie is set to `Secure; HttpOnly`
![alt text](image-6.png)

### Attack

1. Identify a state-changing endpoint that supports method override.
2. Craft a cross-site top-level `GET` request using the override parameter/header.
3. The browser includes the victim's `SameSite=Lax` cookie.
4. The server processes the request, performing the action as the victim.


Session cookie is set to `Secure; HttpOnly`
![alt text](image-6.png)