
Identify a suitable gadget

    In the browser, go to one of the blog posts and post an arbitrary comment. Observe that you're initially sent to a confirmation page at /post/comment/confirmation?postId=x but, after a few seconds, you're taken back to the blog post.

    In Burp, go to the proxy history and notice that this redirect is handled client-side using the imported JavaScript file /resources/js/commentConfirmationRedirect.js.

    Study the JavaScript and notice that this uses the postId query parameter to dynamically construct the path for the client-side redirect.

    In the proxy history, right-click on the GET /post/comment/confirmation?postId=x request and select Copy URL.

    In the browser, visit this URL, but change the postId parameter to an arbitrary string.
    /post/comment/confirmation?postId=foo

    Observe that you initially see the post confirmation page before the client-side JavaScript attempts to redirect you to a path containing your injected string, for example, /post/foo.

    Try injecting a path traversal sequence so that the dynamically constructed redirect URL will point to your account page:
    /post/comment/confirmation?postId=1/../../my-account

    Observe that the browser normalizes this URL and successfully takes you to your account page. This confirms that you can use the postId parameter to elicit a GET request for an arbitrary endpoint on the target site.

Bypass the SameSite restrictions

    In the browser, go to the exploit server and create a script that induces the viewer's browser to send the GET request you just tested. The following is one possible approach:
    <script>
        document.location = "https://YOUR-LAB-ID.web-security-academy.net/post/comment/confirmation?postId=../my-account";
    </script>

    Store and view the exploit yourself.

    Observe that when the client-side redirect takes place, you still end up on your logged-in account page. This confirms that the browser included your authenticated session cookie in the second request, even though the initial comment-submission request was initiated from an arbitrary external site.

Craft an exploit

    Send the POST /my-account/change-email request to Burp Repeater.

    In Burp Repeater, right-click on the request and select Change request method. Burp automatically generates an equivalent GET request.

    Send the request. Observe that the endpoint allows you to change your email address using a GET request.

    Go back to the exploit server and change the postId parameter in your exploit so that the redirect causes the browser to send the equivalent GET request for changing your email address:
   <script>
        document.location = "https://YOUR-LAB-ID.web-security-academy.net/post/comment/confirmation?postId=1/../../my-account/change-email?email=pwned%40web-security-academy.net%26submit=1";
    </script>

    This will become: 
   https://0aea004803075c9080a22b7600170039.web-security-academy.net/my-account/change-email?email=jmx@hotmail.com&submit=1

    Note that you need to include the submit parameter and URL encode the ampersand delimiter to avoid breaking out of the postId parameter in the initial setup request.

    Test the exploit on yourself and confirm that you have successfully changed your email address.

    Change the email address in your exploit so that it doesn't match your own.

    Deliver the exploit to the victim. After a few seconds, the lab is solved.
