# HTTP Request Smuggling
A technique to interfere the way in which frontend and backend servers processes sequences of HTTP requests.
https://portswigger.net/web-security/request-smuggling#what-is-http-request-smuggling
### Principles
- Two separate Servers process the request
    1. Frontend server
    2. Backend server
- Uses HTTP1.1 to make it effective

# Detect
![alt text](image.png)

# Types
### CL.TE
- Front-end server uses the `Content-Length` header
- Back-end  server uses the `Transfer-Encoding` header

### TE.CL
- Front-end server uses the `Transfer-Encoding` header
- Back-end server uses the `Content-Length` header

### TE.TE
- Front-end and back-end servers both support the `Transfer-Encoding` header
