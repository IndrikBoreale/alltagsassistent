# Security

<One sentence: where the project runs and what data it handles, e.g. "<Project> runs on your own computer and stores its data in the local `data/` folder.">

## Reporting a vulnerability

Please report security problems privately through GitHub: open the repository's **Security** tab and click **Report a vulnerability**. Do not open a public issue for them.

Useful details: the affected version, the steps to reproduce, and what an attacker could do.

## How <Project> is meant to run

- <Which hosts and ports it listens on, e.g. only `localhost`.>
- <Whether there is a login; who can reach it.>
- <Where secrets are stored (e.g. plain text in `.env`, excluded from Git).>

## Scope

In scope, for example:

- <Another program or website reading or changing data through the app.>
- <Uploaded or imported files writing outside the data folder, running code, or exposing secrets.>

Out of scope, for example:

- <Setups the docs say are unsupported, e.g. exposing it to a network.>
- Vulnerabilities in dependencies without a way to exploit them here; Dependabot updates those weekly.

## Supported versions

Only the latest release gets fixes. A fix lands on `main` first and ships with the next release.
