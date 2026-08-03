## Lab: Manipulating the WebSocket handshake to exploit vulnerabilities

### Steps
1. Got to `/chat` and type a message
2. In **Burp Proxy**->**WebSockets history** send last message to **Burp Repeater**
3. Edit the message to send `<img src=1 onerror='alert(1)'>`
4. Attack is blocked and Socket connection is terminated
5. Click "Reconnect" from **Burp Repeater** but IP address is banned.
6. In **Proxy** enable **Intercept**. Refresh page `/chat` and 
7. Add header `X-Forwarded-For: 1.1.1.1` and then forward it
8. Click **Connect** to successfully reconnect the WebSocket
   ![alt text](image.png)
9. Now messages have to go through **Intercept** in order to add the header `X-Forwarded-For: 1.1.1.1`
9.  Send WebSocket message:
```html
<img src=1 oNeRrOr=alert`1`>
```
or:
```html
<iframe src='jAvAsCripT:alert`1`'></iframe>
```
![alt text](image-1.png)