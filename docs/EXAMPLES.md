# Example prompts

The examples assume your agent has permission to read the target project. Replace bracketed values before use.

## Create a complete documentation website

```text
Use write-developer-docs. Inspect [repository], its current documentation,
and target release [version]. Identify user types, first-success paths,
feature and API references, and support journeys. Plan a route map and
implement the requested pages in the existing stack. Connect search,
navigation, redirects and related content. Validate the build and record
unverified claims separately. Do not publish unfinished instructions.
```

## Write a feature explanation

```text
Use write-developer-docs to document [feature] for [audience].
Verify the source, permissions, availability, defaults and limitations.
Explain one realistic journey from starting state to visible outcome.
Include a recoverable failure and links to relevant references.
```

## Write an API guide

```text
Use write-developer-docs. Read the public OpenAPI contract and implementation
for [endpoint] in [version]. Write an integration guide with a minimal
valid request, response, authentication, scopes, error handling and safe
retry behavior. Link to the exhaustive API reference. Test only in the
authorized environment and label untested examples.
```

## Update product documentation

```text
Use write-developer-docs and the generic product documentation example.
Inspect the current
docs site source, support pages and actual release. Preserve templates,
component conventions and canonical routes. For each implemented feature,
create an appropriate MDX page, verify prerequisites and user-visible
outcomes, update navigation and search, and run the docs checks.
Keep staff-only details and unverified features out of the public build.
```

## Audit existing docs

```text
Use write-developer-docs to audit [docs directory] against [target release].
Prioritize broken journeys, misleading instructions, missing prerequisites,
incorrect examples, access mismatches and orphaned content. Give evidence,
impact, recommended fixes and retest steps. Implement the fixes if authorized.
```

## What good output looks like

A useful quickstart has one reader goal, verified prerequisites, a short working example, a visible success check and a safe recovery step. A useful site plan maps reader questions to canonical routes and actual evidence. A useful audit separates confirmed defects from proposed improvements. A useful release guide distinguishes before and after behavior with migration and rollback boundaries.

The optional checker can be tested with a build containing a reachable page, a missing local path, an invalid fragment and an orphaned page. The [tests](../tests/) cover these cases.
