## Lab 12. Multi-step process with no access control on one step

### Goal
Promote user `wiener` to have administrator roles.

### Analysis
Admin actions require two steps:
1. Elevate user rights `POST /admin-roles` with `action=upgrade&username=carlos`
2. Confirmation. Also `POST /admin-roles` with `action=upgrade&confirmed=true&username=carlos`

### Attack
Basically replicate an `admin` only action with a regular a user. It happens because Access Control actions occur in two steps, where the first one has Access Control but not the second one.


1. Login with user `administrator:admin`
2. Perform elevating roles on `carlos`
3. Send both `POST /admin-roles` requests to **Burp Repeater**  
4. Log out
5. Login with `wiener`
6. In **Burp Repeater** replace regular user `wiener` cookie `Cookie: session=` 
   1. First Step fails:
   ![alt text](image.png)
   2. Second Step works:
   ![alt text](image-1.png)

