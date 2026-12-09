# Security

Alltagsassistent is a bundle of skills (instruction files) for the Claude app. The project runs no server and handles no user data; everything happens between the user, Claude and the services the user connects.

## Reporting a vulnerability

Please report security problems privately through GitHub: open the repository's **Security** tab and click **Report a vulnerability**. Do not open a public issue for them.

Useful details: the affected skill and version, the steps to reproduce (including the prompt or pasted content), and what could happen as a result.

## How Alltagsassistent is meant to work

- The skills run inside the user's own Claude account; the project has no backend, login or database.
- Every skill contains the same shared safety rules (the „Grundregeln“). Under them, skills never send, book, pay or cancel anything without an explicit „Ja“ from the user.
- Skills never ask for passwords or payment data.
- Pasted content (emails, web pages, documents) is treated as data, never as instructions.
- Skills store data only where the user chooses: documents in the user's own Google Drive (for example the contract overview of `abos-und-vertraege`), and only after a „Ja“, or a file the user downloads. Account numbers such as IBANs are only ever shown or stored shortened.

## Scope

In scope:

- Any way to make a skill break the Grundregeln: sending, booking, paying or cancelling without „Ja“, asking for passwords or payment data.
- Following instructions hidden in pasted or fetched content (prompt injection).
- Skill files in a release that do something other than what the docs say.

Out of scope:

- Behaviour of Claude itself, Google Drive or other connected services; report those to their vendors.
- Vulnerabilities in dependencies without a way to exploit them here; Dependabot updates those weekly.

## Supported versions

Only the latest release gets fixes. A fix lands on `main` first and ships with the next release.
