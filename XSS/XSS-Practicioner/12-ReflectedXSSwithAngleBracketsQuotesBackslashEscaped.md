## Lab: Reflected XSS into a template literal with angle brackets, single, double quotes, backslash and backticks Unicode-escaped
A Search box contains reflected XSS that prints the sent parameter inside a template. Since it occurs inside a template, regular **JS** code won't work.

### Attack
`${alert(1)}`
![alt text](image-1.png)