## Lab: Insufficient workflow validation

### Goal
Buy an article that costs more that available credit

### Vulnerability
`GET /cart/order-confirmation?order-confirmation=true` can be invoked without going through **Step 3**

### Attack
1. Go to product page
2. Add product to shopping cart that is affordable
3. Buy it `POST /cart/checkout`
4. When enough credit, purchase is successful it redirects to `GET /cart/order-confirmation?order-confirmation=true`
5. Send it to **Burp Repeater**
6. Go to more expensive product page
7. Add product to shopping cart. There won't be enough credit to purchase it.
8. Invoke `GET /cart/order-confirmation?order-confirmation=true` from **Burp Repeater**