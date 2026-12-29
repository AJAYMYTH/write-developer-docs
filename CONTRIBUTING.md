# Contributing

Contributions that improve clarity, reliability, accessibility, and portability are welcome.

1. Open an issue for substantial changes. Describe the reader's problem and an example.
2. Create a branch in your fork. Keep changes focused.
3. Update the main skill or its references at the appropriate level. Keep language framework-neutral and project context optional.
4. Cite primary documentation for benchmark claims. Paraphrase the patterns with original examples. Do not copy protected docs or provide private source material.
5. Run the regression checks.

   ```bash
   python3 -m unittest discover -s tests -v
   ```

6. Open a pull request with the motivation, changed files, test results and remaining limitations.

Examples must be synthetic or authorized. Avoid real credentials, personal data, staff-only URLs, unsupported feature claims, and changes that require unrequested production access. Use [SECURITY.md](SECURITY.md) for sensitive reports.
