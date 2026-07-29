## Lab # 1 - OAuth account hijacking via redirect_uri

### Goal
Steal victim's auth code, after logging in

### Vulnerability
Target's website allows redirect to any given url.

**Attacker**: can give the victim a prepared snippet to tell the `oauth` server to redirect to attacker's website along with victim's auth access code

1. User clicks log in, but is redirected to `oauth` provider.
2. User enters `oauth` provider credentials
3. User is redirected to website.

To consider:
1. User logs out
2. User clicks log in, but is redirected to oath provider.
3. User is redirected back to website without entering credentials in `oauth` provider.

This flaw allows user to login again without entering credentials.

### Attack
1. Prepare `1-exploit.html` to deliver to victim
2. Victim's visits the link which makes the redirect-url to send the `oauth` provider code to attacker's website 
3. Attacker can see code intended to the victim
4. Attacker can complete login with
https://YOUR-LAB-ID.web-security-academy.net/oauth-callback?code=STOLEN-CODE