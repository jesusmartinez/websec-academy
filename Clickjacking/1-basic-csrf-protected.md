## Lab: Basic clickjacking with CSRF token protection

### Goal
Create a fake website that renders the target website in a `<iframe>` to make the user click

### Steps
1. Create `1-attack.html`
2. Login in to the target website with victim's credentials
3. Navigate to `/my-account` and notice that it contains the button "**Delete account**"
4. Go to exploit server and change params to adjust the Text "**Test me**" to be on top of the delete button:
    - `$opacity`
    - `top`
    - `left`