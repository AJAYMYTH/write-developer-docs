# Build a documentation site around journeys

## Inventory and route plan

Start with the existing build, rendered navigation, support questions and release scope. Record a row for every in-scope page or missing task. Use a small working table and keep private evidence outside the site.

| Reader and task | Entry query | Canonical route and type | Source and availability | Success check | Inbound and onward links | Action |
| --- | --- | --- | --- | --- | --- | --- |
| New user, install a fictional CLI | install tool | /start/install/ · quickstart | tagged package and install test | version prints | home → install → first run | update |
| Existing user, wrong version | old version after update | /help/version/ · fix | reproduced shell behavior | active path matches | install → fix → install check | add |

Classify other rows as keep, merge, redirect, retire or hold for evidence. Prioritize blocked and frequent tasks, then first success and operational risk. Where evidence of traffic is absent, label priority as an editorial judgment. Track unfinished work and dependencies explicitly.

## Arrange information

- Give the home page a one-sentence purpose, a primary first task, a returning-user path to lookup, and a way to recover. Group by reader goals or supported products. Add role choices only if they change the instructions.
- Offer a start path, guides by task, explanations, reference and problem solving as content warrants. Add examples, migrations and release notes when they exist. Avoid empty categories and duplicate topic trees for each persona.
- Use stable readable slugs, one canonical page per task and durable anchors. Map old URLs and fragments before moves. Preserve working deep links or provide tested redirects. Avoid a version selector unless multiple usable versions exist.
- Give each section a useful landing page when readers arrive there directly. Use short sidebar labels, breadcrumbs for nested paths, a visible current page and an on-page outline for long guides. Set previous and next links by task sequence. Check keyboard access to mobile navigation.
- Search for task verbs, object names, synonyms, exact error text and common abbreviations. Put a concise distinguishing answer in the title and description. Inspect manual indexes, generated indexes, filters and stale search results after changes. Exclude restricted drafts from public builds, feeds, indexes and downloadable content.
- Keep examples and references close. Put a recovery link next to the risky step and a next task after verification. Link back from error pages to the correct checkpoint. Use an absolute URL when leaving the docs host.

## Implement within the project

1. Detect the framework, package manager, content schema, locale and release conventions. Inspect working pages, layout overrides, navigation data, search, asset conventions, redirect rules and existing scripts. Extend them. If asked for a greenfield build without an established stack, choose a small maintainable static setup that fits the constraints and explain the choice.
2. Implement a complete representative journey first. Connect home, page, validation, recovery and next action. For a larger request, apply the verified pattern across the requested scope. Avoid implementing only a homepage or only a plan.
3. Use semantic headings, landmarks, accessible tab controls, clear focus, labeled copy actions and readable contrast. At narrow widths, keep the page within the viewport, let code and wide tables scroll locally, and keep important actions accessible without hover. Provide descriptive alt text and textual steps for screenshots. Use diagrams only where they clarify relationships.
4. Reuse field definitions and snippets from authoritative sources. Keep generated outputs reproducible. Avoid adding packages for formatting already supported by the renderer. Verify the rendered result, including special characters in MDX, code fences, prompts, tabs, in-page anchors and links under a base path.
5. Validate page titles and meaningful descriptions, canonical URL, sitemap, crawl policy and localized or versioned links where supported. Ensure private material is excluded at the source. Search exclusion alone does not protect it.

## Acceptance walk

- Enter via the homepage, search, a shared deep link and an old path if changed. Find the relevant task with a novice's wording. Confirm the page still makes sense when the previous page was skipped.
- Try the shortest safe path in an authorized test environment. Inspect success and one recoverable failure. Test equivalent variants or record the untested ones. Avoid paid actions, real notifications, data loss and production changes during checks.
- Run the project's build, checks and link tests. For static HTML, optionally run `python3 <skill-dir>/scripts/check_site.py <output-directory>` using the actual absolute skill directory. Add `--origin https://docs.example.com` to include absolute links to that host or `--base /docs/` when the directory is mounted under a prefix. Review warnings against the router and preview.
- The helper parses rendered HTML locally. It checks anchor links, local fragments, duplicate IDs, H1 counts, titles and reachability through static links. It skips outbound hosts and does not evaluate JavaScript, redirects, base elements, server routes, hidden content, social metadata, search ranking or example behavior. A dynamic page or navigation can require manual verification. Never describe this as full site validation.
- Report actual checks, target revision and any remaining unknowns. Distinguish a source review from a rendered preview and a live deployment. Do not publish without a request to do so.

## Maintain it

Map a feature release to all affected pages, snippets, error entries, indexes, translated content, examples and redirects. Use a review owner or date only if known. Set review triggers for contract, permission, UI, support or version changes. If analytics are available, examine unsuccessful searches, repeated refinements and recurring support questions. Use them to propose a specific revision and a follow-up check. Never invent metrics.
