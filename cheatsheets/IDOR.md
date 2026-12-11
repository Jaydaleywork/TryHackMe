# Insecure Direct Object References (IDOR)

An insecure direct object reference (IDOR) is an access-control flaw in which an application exposes a reference to an object but does not check whether the signed-in user is authorised to access that object.

## How It Happens

Applications often use identifiers to find records, files or other resources. Authentication confirms who a user is; authorisation determines whether that user may access a particular resource. Each request must be authorised on the server, regardless of whether an identifier appears in a URL, form field or API request.

Obscuring or encoding an identifier is not an access-control measure. Encoded values can be decoded, and unpredictable identifiers do not replace an authorisation check.

## Prevention

- Check the current user's permission for every requested object.
- Apply access-control checks on the server, not only in the user interface.
- Use deny-by-default rules and test them for each object type and operation.
- Avoid exposing unnecessary personal or sensitive data in responses.
- Treat validation and unguessable identifiers as supplementary controls, not substitutes for authorisation.

## Review Checklist

- Can one user access another user's records, files or account details?
- Are permissions checked for every request, including direct API calls?
- Do tests cover both permitted and denied access?
- Are logs and alerts in place for repeated unauthorised access attempts?

Test only systems you own or are explicitly authorised to assess.
