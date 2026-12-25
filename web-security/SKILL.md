---
name: web-security
description: "Use when adding or reviewing sign-in, sign-up, invites, roles, database access rules, API routes or webhooks in a web app, or when asked to check it for security holes."
---

# Web security checks

Work on a local copy. Do not probe a live system unless its owner asked for that.

**A hole is proven by doing it, as a real signed-in user, through the API the app exposes.** Reading the rules is not
enough in either direction. In Postgres, an update that filters on a column also has to pass the read rule for the
changed row, and an API may refuse an update with no filter, so something that looks open in SQL can be closed. Then
keep the attempt as a test.

## Who may write what

- A rule that lets users update their own row lets them update **every column** of it. Try `role`, organisation id,
  plan, verified flag, balance. Grant update on named columns only.
- Update rules need the same checks as insert rules (`with check`), or a row can be moved to someone else.
- Read rules: "same company" is often too wide for phone numbers, salaries or private notes.
- Hosted databases may grant every new table to the public roles by default. Revoke what only the server touches.
- The last admin cannot remove their own admin role.

## Sign-up and invites

- Sign-up metadata is whatever the client sends. Never take a role or organisation from it. An invite is a row only the
  server writes, matched to the invited address.
- Only a verified email may decide whose data is whose.

## Routes

- Every route that uses a service key, or runs without row rules, checks the session **and** the owner. Walk all routes
  and fail on one without a check.
- Every POST, PUT, PATCH and DELETE has request forgery protection. Test both ways from a real page: with the token it
  passes, without it 403. Run this after every framework upgrade.
- Webhooks are excluded from that protection, so each verifies a signature or secret.
- Rate limits behind a proxy use the address the proxy set, not the first `x-forwarded-for` entry, which the client can
  forge. An in-memory map of addresses has a size cap.

## The rest

- Links in email come from the configured site address, never from the request's `Origin` or `Host`.
- Sign-out reloads the page, so cached rows do not show to the next person on the same tab.
- Deleting an account removes what is keyed by email too, not only what has a foreign key.
- Logs hold no personal data or tokens. Stored provider tokens are encrypted.

## Report

For each finding: what was tried, what happened, who could do it, the fix. Say which checks were only read and not tried.
