## Lab: Insufficient workflow validation

### Goal
Buy an article that costs more that available credit

### Steps
1. Go to product page
2. Add product to shopping cart
3. Buy it `POST /cart/checkout`
4. If enough credit, purchase is successful it redirects to `GET /cart/order-confirmation?order-confirmation=true`

### Vulnerability
`GET /cart/order-confirmation?order-confirmation=true` can be invoked without going through **Step 3**

### Attack
1. Go to more expensive product page
2. Add product to shopping cart. There won't be enough credit to purchase it.
3. Invoke `GET /cart/order-confirmation?order-confirmation=true` from **Burp Repeater**