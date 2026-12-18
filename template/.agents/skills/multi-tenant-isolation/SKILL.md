---
name: multi-tenant-isolation
description: "Keeps tenant data isolated in a multi-tenant backend: tenant resolution per request, global versus tenant-owned data, cross-boundary references, role scope on tenant change, and per-tenant migrations. Use when adding a tenant-owned entity, a query, a migration, or an endpoint that changes tenant."
metadata:
  triggers:
    files:
      - '**/*Tenant*.cs'
      - '**/Interceptors/**'
      - '**/Migrations/**'
    keywords:
      - tenant
      - schema
      - tenant_id
      - isolation
---

> Before acting, read `SPECIFICS.md` in this skill's folder if it exists. It holds this repository's exact paths, commands and rules. Start your answer with one line: `SPECIFICS: read` or `SPECIFICS: absent`.

# Multi-Tenant Isolation

## Rules

1. **Resolve the tenant once, per request, from the authenticated identity.** Treat a tenant in the request body or in a client-chosen header as untrusted, because the client can pick another tenant.
   Webhooks and other unauthenticated callers have no identity: resolve their tenant in one place (a signed or looked-up key), never per handler.
2. **Choose one isolation boundary and state it.** Schema per tenant, database per tenant or a discriminator column are valid options. Document the choice in an architecture decision record before writing the first entity.
3. **Global data is separate from tenant data.** Keep identity and catalog data that every tenant shares in a global area, with no direct navigation from tenant data into it.
4. **Cross-boundary links are checked in code** when the database cannot enforce them. Test both sides of each link.
5. **Every tenant-owned query goes through the tenant boundary**, which does the filtering instead of each service. A missing boundary is a data leak, not only a functional bug. Cover it with an isolation test: a second tenant cannot read or write the row.
6. **Changing tenant resets authority.** Roles and permissions belong to one tenant. A tenant change redefines the roles and revokes every active session before a new one is issued.
7. **Migrations run for every tenant boundary.** A new tenant-owned table is created in each boundary by the migration runner, so no boundary is left out.

## Checklist for a new tenant-owned entity

- [ ] Mapped in the tenant context, not in the global context.
- [ ] No database foreign key to global data, or the link is checked in code.
- [ ] Query path goes through the tenant boundary.
- [ ] Isolation test: a second tenant cannot read or write it.
- [ ] Migration applied to every boundary and tested with existing rows.
- [ ] No raw query that bypasses the boundary, and no query across all tenants outside an audited platform path.

## Related Topics

- Data consistency under concurrency: `data-consistency-review`.
- Migration safety: `ef-core-migration-safety`.
- Isolation tests: `db-integration-tests`.
