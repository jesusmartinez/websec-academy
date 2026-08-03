## Lab: SSRF with filter bypass via open redirection vulnerability
To solve the lab, change the stock check URL to access the admin interface at `http://192.168.0.12:8080/admin` and delete the user `carlos`.

## Vulnerability
Basically user can be deleted with URL forwarding. Admin panel is vulnerable.
## Steps:
1. Invoke `/product/stock/` API and observe the parameter `stockApi`
    ![alt text](image-6.png)
    
    There is also another link with redirect to `/product/nextProduct?currentProductId=1&path=/product?productId=2`

    ![alt text](image-12.png)
    ![alt text](image-7.png)
2. Try if redirect URL is vulnerable: `/product/nextProduct?currentProductId=1&path=https://google.com`, which **it is!**
3. Now use the `/product/stock/` to try to access admin panel using the redirect url.

    `/product/nextProduct?currentProductId=1&path=http://192.168.0.12:8080/admin`
![alt text](image-8.png)
    Use URL encoding to bypass error message.
    ![alt text](image-9.png)
4. Use the path to delete user `/product/nextProduct?currentProductId=1&path=http://192.168.0.12:8080/admin/delete?username=carlos` and encode it.
   ![alt text](image-10.png)
   