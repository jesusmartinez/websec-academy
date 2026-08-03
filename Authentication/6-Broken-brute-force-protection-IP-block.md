## Lab: Broken brute-force protection, IP block

Website requests username and password to access, user can try up to 2 times, after that user has to wait 1 minute to try another time. 

### Vulnerability
If user enters correct credentials on the 3rd time, the 1 minute wait resets.

### Goal
Login to the website for user `carlos` and **brute-force** his password using `common-passwords.csv`. 
- Try 2 attempts with `carlos:BRUTE-FORCE-PASSWORD`
- Try 3rd attempt with legit user `wiener:peter`
- Repeat for all passwords in `6-common-passwords.csv` 

### Attack
1. `POST /login` in Burp intruder
2. Select **Pitchfork Attack**
![alt text](image.png)

3. Set **Payload** for username

![alt text](image-1.png)

4. Set **Payload** for password

![alt text](image-2.png)

Review `6-generate_payloads.py` to allign correct password every 3rd attempt. 

>[!TIP] Start with correct username and password on the first attempt.

5. Set **Resource pool** to `Maximum concurrent requests: 1`

![alt text](image-3.png)