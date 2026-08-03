## Lab: Blind XXE with out-of-band interaction via XML parameter entities

### Vulnerability
Website is not protected against `XML` External Entity Injection `XEE`

### Attack
Craft `2-attack.xml` to make `XML` to reach http://BURP-COLLABORATOR-SUBDOMAIN which is controlled by attacker.

![alt text](image.png)
![alt text](image-1.png)
### Notes
- Attack uses `%` (Parameter entity) in order to parse content before `XML` body.
- The Parameter entity triggers regarless if the content, basically, it can be ignored.

