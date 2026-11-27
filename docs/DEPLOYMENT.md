# Deployment guide

Version 1.0.0 is approved only for local demonstration. Do not change the API
host to `0.0.0.0` or publish the service as-is.

Before internet deployment:

1. Select an identity provider and define learner ownership.
2. Enforce authentication and authorization on every state read/write.
3. Add rate limits, request body limits, TLS, CSP, HSTS, and secure logging.
4. Define privacy retention and deletion for tutor history.
5. Use a production ASGI process and static host, not Vite's dev server.
6. Run a new security scan and end-to-end test in the deployed environment.
7. Obtain owner approval and confirm CS50 publication timing.
