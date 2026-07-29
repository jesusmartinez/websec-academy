## Bypass the SameSite restrictions

### Steps
- Send the `POST /my-account/change-email` request to **Burp Repeater**.
- In **Burp Repeater**, right-click on the request and select Change request method. Burp automatically generates an equivalent `GET` request.
- Send the request. Observe that the endpoint only allows `POST` requests.
- Try overriding the method by adding the `_method` parameter to the query string:

`GET /my-account/change-email?email=foo%40web-security-academy.net&_method=POST HTTP/1.1`
- Send the request. Observe that this seems to have been accepted by the server.
- In the browser, go to your account page and confirm that your email address has changed.

### Craft an exploit
- In the browser, go to the exploit server.
- In the Body section, create an `HTML/JavaScript` payload that induces the viewer's browser to issue the malicious `GET` request. Remember that this must cause a top-level navigation in order for the session cookie to be included. The following is one possible approach:
```html
<script>
    document.location = "https://YOUR-LAB-ID.web-security-academy.net/my-account/change-email?email=pwned@web-security-academy.net&_method=POST";
</script>
```
Store and view the exploit yourself. Confirm that this has successfully changed your email address on the target site.

Change the email address in your exploit so that it doesn't match your own.

Deliver the exploit to the victim to solve the lab.