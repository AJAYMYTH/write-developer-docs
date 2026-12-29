# Write Developer Docs

A reusable AI agent skill for planning, writing, building, and maintaining accurate product documentation, developer portals, and help centers.

[Install](#install) · [User guide](docs/USER-GUIDE.md) · [Skill instructions](SKILL.md) · [Examples](docs/EXAMPLES.md) · [Research](references/research.md)

## What it helps you build

- Feature overviews, quickstarts, tutorials, and conceptual explanations.
- API, SDK, CLI, event, and configuration reference pages.
- Help center articles, troubleshooting, release notes, and migration guides.
- Documentation architecture, search, navigation, redirects, accessibility, and maintenance.
- Evidence-based documentation that reflects the implemented product and its actual availability.

The skill works with existing projects and different documentation frameworks. It includes a [product documentation and help center example](references/product-help.md) and original editorial patterns drawn from 14 developer documentation sites.

## Install

If you have Node.js and want to use the [Skills CLI](https://skills.sh/docs), run:

```bash
npx skills add AJAYMYTH/write-developer-docs
```

Review the installer prompt and select your agent and project or global scope. This repository contains one skill at its root. The skill itself has no required runtime dependencies. The optional static HTML checker uses Python 3.9+.

For manual installation in Codex, Claude Code, or other Agent Skills-compatible tools, see the [user guide](docs/USER-GUIDE.md).

## First request

```text
Use write-developer-docs to inspect this repository and its existing docs.
Create a first-success quickstart for new users. Verify supported versions,
prerequisites, commands, expected results, and recovery instructions.
Integrate it with existing navigation and report the checks you performed.
```

For a larger project, request a documentation inventory and route map first. Ask the agent to implement the pages, run the existing build, and report any claims that still need evidence.

## How it works

| Stage | Result |
| --- | --- |
| Inspect | Source and release evidence for consequential claims |
| Plan | Reader journeys, content types, and prioritized pages |
| Write | Purposeful titles, concrete examples, expected results, and recovery |
| Integrate | Existing content schema, navigation, search, and related links |
| Validate | Build, example checks, link checks, and stated limitations |
| Maintain | Updates tied to changing features and versions |

## Repository layout

| Path | Purpose |
| --- | --- |
| [SKILL.md](SKILL.md) | Agent workflow and triggering metadata |
| [references/page-recipes.md](references/page-recipes.md) | Content templates and writing techniques |
| [references/site.md](references/site.md) | Portal architecture and acceptance |
| [references/research.md](references/research.md) | Research notes with primary-source links |
| [references/product-help.md](references/product-help.md) | Reusable product help center example |
| [scripts/check_site.py](scripts/check_site.py) | Read-only local static HTML checker |
| [docs/USER-GUIDE.md](docs/USER-GUIDE.md) | Setup and usage instructions |
| [docs/EXAMPLES.md](docs/EXAMPLES.md) | Copyable example prompts and brief evaluations |
| [tests/](tests/) | Regression checks for the checker and skill package |

## Validate a static site

After building your documentation, pass the rendered HTML directory to the checker. For example, for a site with output in `dist`:

```bash
python3 scripts/check_site.py /path/to/docs/dist
```

It reports missing local links and fragments, duplicate IDs, missing page titles, H1 warnings, and pages unreachable through static links from the root. Errors exit with status 1. Warnings need human review. The checker does not execute JavaScript, test external links, or verify the truth of a page.

Run the project's own build and tests too. See the [site guide](references/site.md) for a more complete acceptance process.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). Keep source-based instructions accurate and project-specific knowledge optional. Run the included regression suite before submitting a pull request.

## License and attribution

Licensed under the [MIT License](LICENSE). The writing patterns are independent observations of publicly accessible documentation and are linked to their original sources in the [research notes](references/research.md). No affiliation with the companies referenced is implied.
