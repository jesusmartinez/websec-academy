## Lab: Basic SSRF against another back-end system
Delete user `carlos` by using the admin interface.

## Steps:
1. Invoke `/product/stock/` API and observe the parameter `stockApi`
   ![alt text](image-1.png)
2. Check other apps running in other addresses withing `http://192.0.X:8080` by using Burp Intruder. Got from `2` to `255`.
   ![alt text](image-2.png)
3. Observe IP `192.168.0.190` gave a `404` response.
   ![alt text](image-3.png)
4. Use `stockApi=http://192.168.0.190:8080/admin` and follow same steps to remove user `carlos`