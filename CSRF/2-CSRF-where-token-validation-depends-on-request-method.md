## Lab: CSRF where token validation depends on request method

**First attack**: Tried to perform `XSS -> 15-ExploitingXSS-to-bypass-CSRF-defenses` but site is not susceptible to crafted `<script>`

### Discovery
Analyze `POST` call:
![alt text](image-8.png)
`POST /my-account/change-email` must contain **CSRF** token, however it accepts `GET` without it.
![alt text](image.png)

>[!TIP] Crafted attack script has to do a GET 

### Pre-requisites
1. Victim is logged-in the target website
2. Victim opens visits attacker's link which contain the `<html>` attack
3. Attack performs changes in the target website, website thinks requests originates from victim's computer

### Attack
1. Craft `2-attack.html` and load it in attacker's server. Use **Burp Engagement Tools** to generate `CSRF` HTML form
   ![alt text](image-11.png)
   ![alt text](image-12.png)
2. Deliver to the victim via link, to visit attacker's server
3. Victim visits the malicious link 
4. Malicious `<html>` script changes victim's email by attacker's email
