## Lab: CSRF where token is tied to non-session cookie

Request contains `csrf-key` in the cookie and `csrf` token as parameter.

![alt text](image-1.png)

### Analysis
1. Test is `csrf` token is tier to the `csrf-key` cookie. Submit invalid `csrf` token.
![alt text](image-2.png)
2. Test a valid `csrf` token from another user. 
   - It also says invalid.
3. Test a valid `csrf` token and the `csrf-key` cookie from another user. But leave the same `session`
![alt text](image-3.png)
    - This time, it succeeds by reusing victim's `session` only.

### Exploit
1. Inject `csrf-key` in the cookie.
    - `/search` uses the url param and sets it as cookie. By crafting a string that creates an additional cookie, the `csrf-key` can be injected
      - `/search=hat%0d%0aSet-Cookie:%20csrfKey=ATTACKERS_VALUE`

![alt text](image-4.png)

2. Send a `csrf` attack with a known `csrf` token. 

### Attack
1. Craft a`csrf` attack that submits a `<form>` but instead of using `JS` to submit it. The `/search` exploit must be invoked first.
2. Below the crafted `<form>` create an `<img>` element that invokes the `/search=hat%0d%0aSet-Cookie:%20csrfKey=ATTACKERS_VALUE`. Add an `onerror` function that triggers the `<form>` submit. See `5-attack.html`
3. Deliver attack to the victim. Assuming the victim triggers it.
![alt text](image-5.png)