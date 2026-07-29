## Lab #1 - Web Cache Deception
[Lab link](https://portswigger.net/web-security/web-cache-deception/lab-wcd-exploiting-path-mapping)
### Target
Exploit the Web Cache Deception and retrieve another user's `API Key`

### Analysis

Testing for Web Cache Deception:
1. Login with account and send requests to `/my-account`
	- Observe that sending requests to `/my-account/abc` returns a valid response
	- Same for `/my-account/abc.js`
2. Notice that with the first response is sent to `/my-account/abc.js`
	- Comes with headers:
		- `X-Cache: miss` indicating that response wasn't served from cache
		- `Cache-Control: max-age=30` suggesting that the cache for this served response is 30 seconds. If called again it within 30 sec the same response will be served.
3. Notice that next time within 30 sec that `/my-account/abc.js` is called, it returns header:
	- `X-Cache: hit` indicating that response was served from cache

### Exploit

```html
<script>document.location="https://target-site.com/my-account/abc.js"</script>
```
- When victim is delivered with it, the response for `/my-account` contains sensitive information from the victim
- If the hacker access request `my-account/abc.js`, within 30 sec it will be able to see victim's sensitive information.

>[!WARNING] Target site resolves /my-account/abc.js as an static file and caches it