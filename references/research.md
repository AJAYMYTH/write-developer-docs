# Patterns from 14 developer documentation sites

Use these primary pages as editorial examples. Each observation concerns the linked page. The final instruction in each entry is a design recommendation. Recheck a page before relying on a changing product detail. Do not copy a company's wording, design, feature set or access rules.

## Help readers decide where to start

1. **Cloudflare** · [Docs home](https://developers.cloudflare.com/) exposes search, a sidebar filter and task guides. [Workers CLI](https://developers.cloudflare.com/workers/get-started/guide/) leads from setup through local preview to deployment and addresses a browser issue at the login step. Put the first check before the first public change. Place a recovery link where a user can first get stuck.
2. **Shopify** · [Dev Docs](https://shopify.dev/docs) separates apps and storefronts. [App scaffolding](https://shopify.dev/docs/apps/build/scaffold-app) describes the recommended path and redirects developers who only need credentials. Give the common path priority and let readers rule it out before installing anything.
3. **Salesforce** · [Lightning Web Components](https://developer.salesforce.com/docs/platform/lwc/guide/get-started-introduction.html) defines the technology, names eligible editions and offers paths for coding, setup, learning and data. Lead with a practical definition and show availability where the choice happens.
4. **Meta** · [Horizon Unity quickstart](https://developers.meta.com/horizon/documentation/unity/unity-tutorial-hello-vr/) distinguishes one-time hardware and software preparation from work repeated per prototype. It helps readers pick a test method. Label repeated setup by scope so returning users can skip precisely the right work.

## Make a walkthrough safe and reproducible

5. **Microsoft** · [Azure Functions CLI](https://learn.microsoft.com/en-us/azure/azure-functions/how-to-create-function-azure-cli?pivots=programming-language-python) previews cost and pairs tool requirements with version checks. Provide a way to detect a mismatch and branch for platform differences only where commands diverge.
6. **Google (Alphabet)** · [Cloud Run Python](https://docs.cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service) distinguishes choosing a project, enabling services and authorizing the build identity. State who performs each action and on which resource. Give a reader without access a useful request to send to the owner.
7. **Amazon** · [AWS S3 introduction](https://docs.aws.amazon.com/AmazonS3/latest/userguide/GetStartedWithS3.html) follows a bucket and object through creation, use, copying and deletion. Carry one recognizable example across steps. Scope cleanup to the sample and explain what would be lost.
8. **Apple** · [TestFlight overview](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview/) follows the handoff between developer and tester through feedback. [Swift Pathway](https://developer.apple.com/swift/get-started/) connects concepts with tools and further study. At a handoff, name the next actor, the signal to wait for and where feedback goes.
9. **NVIDIA** · [CUDA Linux installation](https://docs.nvidia.com/cuda/cuda-installation-guide-linux/) uses compatibility tables, support policies and pre-installation checks. Pull intersecting requirements into a tested combinations table. Distinguish an untested combination from a known incompatibility.

## Explain a developer interface

10. **Stripe** · [Webhook guide](https://docs.stripe.com/webhooks) connects configuration to event handling and signature verification. [Error reference](https://docs.stripe.com/api/errors) separates HTTP classes, types and fields. Put the integration sequence in a guide and the exact contract in a linked lookup page. Show one failure the reader can recognize and handle.
11. **OpenAI** · [Developer quickstart](https://developers.openai.com/api/docs/quickstart) connects credential setup to SDK installation and the first call. Use one self-contained example per supported runtime. Keep credentials out of the snippet and describe a stable success signal for variable outputs.
12. **Anthropic** · [Get started with Claude](https://platform.claude.com/docs/en/get-started) branches by local development or automated environment before the first request. Explain which environment the reader is in before they copy a command. Rejoin the paths at a common result when possible.

## Teach without front-loading a glossary

13. **GitHub** · [Hello World](https://docs.github.com/en/get-started/using-github/hello-world) introduces repositories, branches, commits and pull requests as the learner changes one project. Define a term in the step where it becomes useful. Make the next step consume the result of the previous one.
14. **Docker** · [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/) builds a mental model around a process, contrasts it with a VM and closes with a knowledge check and related material. Pair a familiar example with one boundary case. Ask readers to predict what changes when they act.

## Combine selectively

- For a public help article, use Shopify's early routing and Apple's actor handoff. Omit SDK setup and broad product history.
- For a CLI or infrastructure tutorial, combine Microsoft's version checks, Cloudflare's local checkpoint and AWS cleanup. Add NVIDIA's matrix only if platform combinations matter.
- For a first API call, use Anthropic's environment choice and OpenAI's small example. Link to a Stripe-style error entry and document the caller's permissions as in Google Cloud.
- For onboarding, use Salesforce's starting choices and GitHub's continuous example. Prefer Meta's frequency table for repeated use and Docker's prediction question for a conceptual lesson.
