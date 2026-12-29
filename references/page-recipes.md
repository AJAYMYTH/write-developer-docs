# Page recipes and writing decisions

Use the smallest recipe that answers the reader's question. Use these outlines to write finished prose. Omit irrelevant sections and resolve placeholders. A guide may link to several references. A lookup should still work when opened directly from search.

## Feature overview

Start with what changes for a specific reader. Define the object, describe a trigger and show an outcome. Add a boundary that affects the reader's decision. For example, in a fictional task app, “Archive a board to remove it from your active list. Members can still open it from the archive. To remove a member's access, change the board permissions.” This explains three different consequences without a sales pitch.

- Place access, availability and meaningful costs near the top. Explain the default, alternatives and what each choice affects.
- Use a decision table when choosing between modes. Columns can be goal, recommended option, consequence and where to start.
- Trace one example before and after an action. State what remains unchanged and who else can see it. Identify delays, reversibility, ownership or scope where relevant.
- For a stateful feature, map current state, permitted actor, trigger, visible result, next action and exceptional exit. Split separate actors into their own guides when needed.
- End with one recommended action and a link to limits or reference. Avoid repeating the full procedure.

## First success or tutorial

Use a minimal first success for a quickstart. For a tutorial, extend the same example in small working increments and briefly explain why each step changes the result.

1. Promise a concrete artifact and name the intended environment. Indicate time or cost only when supported. State what can be done without an account.
2. Separate setup once per person, device or project from repeatable steps. Give version checks and required permissions. Link to setup the reader may have completed.
3. Use one path and one sample object. Specify the file, working directory, shell and replacement values before the first command. Show the initial state for edits.
4. Give an early local or read-only checkpoint. Then change one thing and describe what the reader should see. Include a small test after an important boundary such as authentication or deployment.
5. Explain the final result in the reader's own terms. Include cleanup for temporary resources and a way to continue safely. Show the exact scope of deletion before cleanup.
6. For variable AI output, test a schema, property or outcome. Label possible wording as illustrative. State the model or runtime used, input handling, usage implications and fallback only when verified.

## Task or how-to

Title with the reader's verb and object. Start at the actual entry point. Put unusual conditions before the first affected step.

- Write each step as an imperative. Use **exact UI text** and `literal identifiers`. Explain the resulting state where it helps readers choose what to do next.
- Give a recommendation before presenting alternatives. Put a short branch inline, use tabs for equivalent variants and split pages for materially different workflows. Make each copied tab self-contained.
- For an asynchronous action, distinguish accepted, running, complete and failed states as applicable. Show where to check progress and what to do after an interruption. State when repeating a step can duplicate work.
- Close with confirmation, a likely failure with a remedy, and undo instructions or an explicit irreversible consequence. Put warnings before the irreversible action.

## Explanation or architecture

Answer one “why” question. Start with the everyday problem. Define terms as they become necessary. Walk one input through boundaries, name who owns state, then explain a tradeoff or failure. Use a small diagram for branching, ownership or sequence when it adds information. Describe its essential takeaway in text. Exclude private infrastructure from public diagrams. End with a prediction the reader can now make and a worked answer.

## API, SDK, CLI or configuration reference

Use the project's public specification and tested implementation for the target release. Identify generated regions and update the generator source. Surface mismatches for review before documenting disputed behavior.

| Surface | Include where applicable |
| --- | --- |
| HTTP | Method, base URL by environment, version, path, authentication, scopes, content type, path/query/header/body locations, minimal request, success status, response, errors |
| SDK | Package and version, import, signature, argument types, return type, async behavior, exceptions and one executable call |
| CLI | Installation or version check, synopsis, arguments, flags, defaults, environment, working directory, stdout, stderr, exit statuses and side effects |
| Configuration | File location, allowed types, units, ranges, default, precedence, reload or restart requirements and an effective-value check |
| Event | Producer, subscription, trigger, payload version, delivery semantics, duplicate handling, retries, acknowledgment, official verification method and local test |

For every field distinguish required, optional, conditionally required, nullable and omitted. Include a realistic safe value and explain whether examples are complete or abbreviated. For collections show pagination and end-of-list detection. For writes document supported idempotency and what happens on retry. Avoid guessing defaults, undocumented response keys or error bodies.

Pair the smallest valid input with its result and one recoverable failure. Map errors to a stable identifier, cause, remedy and retry conditions. Link generated exhaustive details from the guide. Keep secrets in named environment variables with dummy values. Never embed a live credential or imply that a browser can safely store a server secret.

## Troubleshooting and support

Use the visible symptom or exact error in the title. State what success looks like. Order checks by likelihood, safety and effort. Prefer a diagnostic test to a speculative cause.

| What you see | Check first | If confirmed | Verify |
| --- | --- | --- | --- |
| Fictional preview still shows the old title | Compare the open preview's revision with the edited revision | Open the preview for the edited revision | Look for the changed heading |
| The revision matches but the heading is old | Check which file supplies the rendered title | Correct that page's title field | Rebuild and inspect the same page |

Provide an exit for readers who cannot sign in. List safe information to collect, details to redact, the right verified channel and when to stop retrying. Avoid asking for full logs or posting private information. Link known incidents only when checked. Keep sensitive reporting separate.

## Migration or release change

Name the version range and affected readers. Give a detection check, behavior before and after, verified dates, replacement, ordered migration, compatibility window, validation, rollback limits and breaking edge cases. Pair each obsolete call or setting with its replacement. For a changelog, group by reader impact and link to the migration page. Retain older instructions only in the appropriate version.

## Line editing pass

- Replace “Use the powerful dashboard to seamlessly manage your projects” with a specific action and check, such as “Open **Projects** and select a name. Check the owner shown beside the title.” Treat invented examples as fictional.
- Replace “An error occurred. Try again” with what the reader can inspect and when retrying is safe. Avoid implying that a fix always works.
- Use parallel headings, concrete nouns, short paragraphs and descriptive links. Explain unfamiliar terms once. Preserve identifiers when translating. Keep error text searchable.
- Keep command input and expected output in separate language-tagged blocks. Omit shell prompts from copyable commands. Mark partial responses outside JSON. Keep examples consistent across prose, tabs and screenshots.
- Use notes for optional context, warnings for consequences and tables for comparisons. Never hide required setup or warnings in collapsed sections.

## Worked CLI example for a different project

Use the following fictional Tap v2 release as a pattern for a task with no website or account. Its entire contract is local first-line preview and a missing-file error. Leave installation, additional flags and unsupported formats out of this example.

### Preview the first line of a file

With Tap v2 installed, open a Linux terminal in the folder that contains `demo.txt`. Tap reads the file locally and prints the first line. It makes no server changes.

1. Run `ls` and check for `demo.txt`. If you don't see it, open the folder containing the file before continuing.
2. Run the preview.

   ```bash
   tap preview --file demo.txt
   ```

If the first line of the file is `Hello, Tap!`, the terminal displays the following text.

```text
Hello, Tap!
```

If Tap prints `E_FILE` and exits with code `2`, check the current folder and the capitalization of the filename. Run the preview again when `ls` shows `demo.txt`.
