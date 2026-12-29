# OSSIES project profile

Apply this optional profile when documenting OSSIES at [docs.ossies.in](https://docs.ossies.in). OSSIES focuses on open-source collaboration. The topics below are editorial candidates. Verify the current product, code and release before publishing instructions. This public profile contains no private project source.

## Discover the documentation implementation

1. Inspect the actual project instructions, content schema, existing pages and release status. If the docs use Astro and Starlight, follow the existing MDX conventions and preserve configuration, theme and components. Check the documentation package's build and typecheck commands.
2. Inspect the rendered sidebar, breadcrumbs, search index, page outline, homepage cards and page-copy controls. Add new pages to all active discovery paths. Check both the framework's generated navigation and any custom navigation.
3. Start each page with the metadata and heading levels supported by its renderer. When metadata creates the H1, begin the article body with H2. Keep public help accessible signed out. Use confirmed application URLs for app actions and confirmed documentation URLs for articles.
4. Check the current source and the published interface separately. Protect staff routes, controls, records, secrets, private thresholds and implementation details. Verify release flags and access. Test safe paths using synthetic data without creating production records.

## Candidate documentation map

| Reader goal | Content to document if available |
| --- | --- |
| Discover or join a project | Contributor onboarding, first task, prerequisites, observable outcome |
| Maintain a project | Repository onboarding, data access, permissions, ownership and update behavior |
| Understand contributions and reputation | Eligibility, evidence, visible state, limitations and appeal options |
| Secure an account | Sign-in, MFA, fallback and recovery |
| Manage personal data | Export or deletion eligibility, implications and confirmation |
| Get help | Signed-in and signed-out support, issue reporting and recovery |
| Report security problems | Verified private reporting channel and safe information to include |

Preserve existing working URLs. Add or split pages based on actual user journeys and evidence. Do not infer a feature, scoring formula, timeout, quota, notification or API from a topic heading.

## Worked draft

Use this as a fictionalized MDX example of an OSSIES help article. Replace editorial placeholders only after verifying the routes, labels and capabilities. Do not include unresolved placeholders in a public docs site. The sample is illustrative and does not claim the workflow has been deployed.

```mdx
---
title: Report a bug in OSSIES
description: Describe what went wrong and check whether your report was recorded.
---

Use the verified support channel to report a reproducible problem. If the issue may expose someone’s data or allow unauthorized access, use the verified private security reporting channel.

## Prepare a short example

Write the smallest set of steps that shows the issue. Remove passwords, tokens, recovery codes and private details from diagnostics or screenshots.

For example, a fictional search report might say:

> I searched for “example” and opened a result. When I went back, the search box was empty. I expected to see the query and its results.

## Send and check your report

1. Open [verified support entry point].
2. Enter the steps, expected result and actual result using the available form.
3. Review what information will be sent. Submit using the confirmed action.
4. Look for [verified acknowledgment or receipt].

If you cannot verify receipt, use [confirmed fallback channel] before sending a duplicate report.
```

## Review before publishing

- Confirm that each step, label, URL and acknowledgment exists in the target release.
- Distinguish a recorded request from a human reply and a resolved issue.
- Do not promise automated email confirmations or response times without evidence.
- Confirm the signed-out help path and the separate security reporting path.
- Test whether a new reader can find the article with “report a bug”, “ticket” or “can't sign in”.
