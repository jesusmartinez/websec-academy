# API recon
```
- /api
- /swagger/index.html
- /openapi.json
- /api/swagger/v1
- /api/swagger
```

### ToDos
- Explore possible paths as above
- Search for possible `DELETE`
- When `GET`, try also `OPTIONS` and `PATCH` methods
- Adjust `Content-Type` header to `application/json`
  - Example for `GET /api/products/1/price`, try `PATCH /api/products/1/price` and pass parameters inside `{}`
- For two `GET` and `POST` requests of the same url, find parameters in `GET` that be used in `POST`, example `chosen_discount`