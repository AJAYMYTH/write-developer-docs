# Product documentation and help center example

Use this reference when a project has a public product documentation site, account-based features, or a help center. Adapt the workflow and terminology to the actual product and target release. All examples below use fictional behavior and placeholder destinations. Verify availability before publishing.

## Discover the documentation implementation

1. Inspect the project instructions, documentation configuration, content schema, current pages, UI, public specifications and tests. Preserve the chosen framework, design system, existing URLs and content conventions.
2. Review generated and custom navigation, breadcrumbs, search, home page cards, page outlines and copy controls. Connect new pages to applicable discovery paths. Check mobile and signed-out views.
3. Follow the renderer's metadata and heading conventions. When metadata renders the H1, start content headings at H2. Use confirmed destinations when linking from documentation to the product. Keep private operational details and secrets out of the public build.
4. Run the project's documentation build and type checks when defined. Inspect direct links, navigation, search, layout, and safe completion paths in preview. Record untested production behavior separately.

## Candidate documentation map

| Reader goal | Document when confirmed |
| --- | --- |
| Start using the product | Prerequisites, onboarding, first successful result |
| Complete a task | Entry point, permissions, steps, expected result, limitations |
| Manage a resource | Creation, ownership, changes, visibility, removal and recovery |
| Use an integration | Authentication, configuration, example, errors and safe retry |
| Secure an account | Sign-in, authentication methods, fallback and recovery |
| Manage personal data | Available controls, consequences, verification |
| Get product help | Available support channels, reporting a problem, checking receipt |
| Report security problems | Verified private reporting channel and safe information to include |

Use actual reader needs to decide which topics belong in the navigation. A heading is a content proposal until product evidence confirms the functionality.

## Worked MDX draft

This fictional example assumes a product has a support form, an acknowledgment, and a verified fallback channel. The bracketed phrases are editorial placeholders. Replace them using source evidence before publishing.

```mdx
---
title: Report a bug
description: Describe what went wrong and check whether your report was recorded.
---

Use [verified support channel] to report a reproducible issue. If the issue may expose private data or allow unauthorized access, use [verified private security reporting channel].

## Prepare a short example

Write the smallest sequence of actions that reproduces the problem. Remove credentials, private details and recovery codes from diagnostics or screenshots.

For example, a fictional search report might say:

> I searched for “example” and opened a result. When I went back, the search box was empty. I expected to see the query and results.

## Send and check your report

1. Open [verified support entry point].
2. Enter a short subject, reproduction steps, expected result and actual result using the available fields.
3. Review any optional diagnostics and submit using the confirmed action.
4. Check [verified acknowledgment or receipt].

If you cannot verify receipt, use [confirmed fallback channel] before sending a duplicate report.
```

## Review before publishing

- Verify every UI label, field, destination and acknowledgment against the target release.
- Distinguish a recorded request from a human reply and a resolved issue. Avoid unverified notifications or response times.
- Confirm the signed-out help path and the separate security reporting path.
- Test whether readers find the article using everyday phrases such as “report a bug”, “support” and “can't sign in”.
- Replace all editorial placeholders and remove any instructions for unconfirmed features. Keep the verification notes outside public copy.
