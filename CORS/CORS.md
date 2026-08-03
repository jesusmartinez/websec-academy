# CORS
**CORS vulnerabilities:** Misconfigured Cross-Origin Resource Sharing policies that let unauthorized websites read sensitive responses from a user's authenticated browser.

> [!Caution]
> `Access-Control-Allow-Origin` specifies the `Origin` sites that are allowed to access the website. If non-enforced, any evil websites can access its public resources.

> > [!Caution]
> `Access-Control-Allow-Credentials` allows credentials to be passed in the request, either cookies, certificates or auth headers.

### Requisites
- Response Header ->  `Access-Control-Allow-Credentials: true`

### Diagnose
- Add request header:
    - `Origin: https://example.com` if it responds, then is **CORS** susceptible
    - `Origin: null` if it responds, then is **CORS** susceptible
- Observe Response header: `Access-Control-Allow-Credentials: true` suggesting that it may support **CORS**.
- Add Request header: `Origin: http://subdomain.lab-id`
    - Observe Response header: `Access-Control-Allow-Origin: http://subdomain.lab-id` containing the subdomain
    - Confirming that the **CORS** configuration allows access from arbitrary subdomains, both `HTTPS` and `HTTP`.
- Look for URLs that use the subdomain like
    - `Host: stock.web-security-academy.net`

### Attacks
- Exfiltrate victim's info to attacker's website using 
    1. `<script>` to send `GET` along with victim's data
    2. `<iframe> <script>`
    3. `document.location` with url parameters containing `<script>`

### Defenses
- Set header `Access-Control-Allow-Origin` correctly. Only trusted sites.
- Avoid `null`. `Access-Control-Allow-Origin: null`
