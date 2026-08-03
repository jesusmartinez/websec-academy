## Lab: Web shell upload via extension blacklist bypass

### Goal
Upload an `php` exploit file to deliver contents of server information

### Vulnerability
1. `POST /my-account/avatar` allows to upload files. But it doesn't allow to upload `php` extensions
![alt text](image.png)
![alt text](image-1.png)

### Attack
1. Prepare `php` file `4-exploit.php`
2. `POST` call with a test file, `php` one 
3. **Burp repeater** for `POST /my-account/avatar` and change 3 things:
    1. Change the value of the filename parameter to `.htaccess`

    `Content-Disposition: form-data; name="avatar"; filename=".htaccess"`

    2. Change the value of the `Content-Type` header to `text/plain`.
    
    `Content-Type: text/plain`

    3. Replace the contents of the file (your `PHP` payload) with the following Apache directive:
    `AddType application/x-httpd-php .l33t`

    This maps an arbitrary extension (`.l33t`) to the executable `MIME` type `application/x-httpd-php`. As the server uses the `mod_php` module, it knows how to handle this already.
![alt text](image-2.png)
For the same of the example extension can be `.l33t`, `.shell`,  etc.
4. Send again the `POST` request with the file `exploit.l33t` (or in screenshot is called `shell.shell`)
   ![alt text](image-3.png)
5. Go to server url 
https://0a7c007a033fe04781ac8960001f00f4.web-security-academy.net/files/avatars/exploit.l33t