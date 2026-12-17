# ADR 0013: Use a globally unique email as the user identity

- **Status:** Accepted
- **Date:** 2026-11-14

## Context

The design document (section 8.2) states that a user email is unique per tenant.
Django's authentication needs the login field (`USERNAME_FIELD`) to identify one
user. With per-tenant uniqueness the login would also have to receive a tenant
identifier, which complicates the login flow and the JWT endpoints.

## Decision

Users sign in with an email that is unique across the whole system and stored in
lowercase. Each user belongs to at most one tenant. Platform staff users have no
tenant. A database check constraint requires a tenant for every non-staff user.

## Consequences

- Simpler login: email and password only.
- A person who works for two merchants needs two emails until a membership model
  is introduced.
- The data model in the design document must be read with this change.

## Alternatives considered

- Unique `(tenant, email)` with the tenant in the login request: rejected, more
  complex flow for little benefit at this stage.
- A membership table between users and tenants: postponed, no requirement needs it
  yet.
