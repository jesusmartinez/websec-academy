### Requisites
- Response Header ->  `Access-Control-Allow-Credentials: true`

### Diagnose
- Add request header:
    - Origin: https://example.com if it responds, then is **CORS** susceptible
- Observe Response header: `Access-Control-Allow-Credentials: true` suggesting that it may support **CORS**.
- Add Request header: `Origin: http://subdomain.lab-id`
    - Observe Response header: `Access-Control-Allow-Origin: http://subdomain.lab-id` containing the subdomain
    - Confirming that the **CORS** configuration allows access from arbitrary subdomains, both `HTTPS` and `HTTP`.
- Look for URLs that use the subdomain like
    - `Host: stock.0ac600e604de1c1880a9039c00fa00a7.web-security-academy.net`

### Attacks
- Exfiltrate victim's info to attacker's website using 
    1. `<script>` to send `GET` along with victim's data
    2. `<iframe> <script>`
    3. `document.location` with url parameters containing `<script>`

### Defenses
- Set header `Access-Control-Allow-Origin` correctly. Only trusted sites.
- Avoid `null`. `Access-Control-Allow-Origin: null`
