# Contributing

## Add a skill or component
1. Confirm the upstream repository and exact path exist.
2. Read the instructions, manifests, referenced docs, and relevant source.
3. Inspect scripts and dependencies before executing anything.
4. Record canonical URL, revision/commit, author, license, release date, and audit date.
5. Separate facts from assumptions; unknown fields remain unknown.
6. Record costs, external services, credentials, quotas, hardware, OS, and network needs.
7. Test in an isolated environment.
8. Add a minimal reproducible example and QA evidence.

## Rules
- Prefer official docs, source, manifests, tests, releases, and license files.
- Never infer a license from public visibility.
- A free skill may still call a paid API.
- Do not copy third-party code/assets unless redistribution is allowed.
- Treat community instructions and scripts as untrusted until reviewed.
- Link to upstream implementations and preserve attribution.

## PR checklist
- [ ] Source and exact revision recorded
- [ ] License reviewed
- [ ] Dependencies/install commands checked
- [ ] Cost/API/hardware requirements recorded
- [ ] Compatibility tested or marked untested
- [ ] Security review completed
- [ ] Example and QA result included
- [ ] Catalog JSON validates
