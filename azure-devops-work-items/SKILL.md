---
name: azure-devops-work-items
description: Inspect, query, create, update, and comment on Azure DevOps work items. Use when the user asks to work with Azure Boards work items, WIQL queries, or the Azure DevOps Work Items REST API.
compatibility: Requires uv, network access to Azure DevOps, and an ADO_TOKEN or ado_token environment variable containing a PAT.
---

# Azure DevOps Work Items

Use the bundled CLI to work with Azure DevOps work items. The skill uses an
open Agent Skills folder, Markdown instructions, and a standalone command-line
tool. It does not depend on a particular LLM or agent product.

## Configuration

The CLI reads authentication from `ADO_TOKEN` or `ado_token`. Never put the
token in a command, prompt, transcript, URL, or output file.

Provide an organization and project with command options or environment
variables:

- `--organization`, `ADO_ORGANIZATION`, or `ado_organization`
- `--project`, `ADO_PROJECT`, or `ado_project`

An organization can be an Azure DevOps Services name, an Azure DevOps Services
URL, or a full Azure DevOps Server collection URL. Use a full URL for services
not hosted at `dev.azure.com`.

If either value is missing and cannot be inferred from the user's request, ask
for it. Do not guess.

## CLI location

Run the CLI with `uv` from this skill's directory:

```text
uv run scripts/ado_work_items.py --help
```

The CLI uses PEP 723 metadata, so `uv` installs its one dependency in an
isolated environment. No separate project, virtual environment, SDK, or
LLM-specific integration is required.

## Work-item workflow

1. Prefer a narrow WIQL query before fetching complete work items.
2. Use a small field selection for large result sets.
3. Fetch full items or relations only when the result requires them.
4. Inspect the latest item state before updating it.
5. Treat writes as intentional. Summarize the planned field changes before
   creating or updating an item unless the user already explicitly requested
   them.
6. Return identifiers and concise results, not raw PATs or authorization
   headers.

## Read commands

Get one or more work items:

```text
uv run scripts/ado_work_items.py --organization contoso --project Fabrikam get 123 456 --fields System.Id,System.Title,System.State
```

Query with WIQL:

```text
uv run scripts/ado_work_items.py --organization contoso --project Fabrikam query --wiql "SELECT [System.Id], [System.Title] FROM WorkItems WHERE [System.State] = 'Active'"
```

WIQL can instead be read from a file with `--wiql-file`. Other read operations:

```text
... list-types
... list-fields
... updates 123
... comments 123
```

## Write commands

Create an item with fields supplied as JSON:

```text
uv run scripts/ado_work_items.py --organization contoso --project Fabrikam create --type Bug --fields-json '{"System.Title":"Checkout fails","System.State":"New"}'
```

`--fields-json` and `--operations-json` accept inline JSON or `@path/to/file`.
For routine updates, repeat `--field` using `reference-name=value`; JSON-looking
values are decoded automatically:

```text
... update 123 --field System.Title="Revised title" --field Microsoft.VSTS.Common.Priority=1
```

For removals or relationship changes, pass a JSON Patch array with
`--operations-json`. Add a work-item comment with:

```text
... add-comment 123 --text "Verified in the staging environment."
```

All API writes support the Azure DevOps `7.1` API version. The update operation
also supports `--bypass-rules` and `--suppress-notifications` when explicitly
required.

## Extending the skill

Keep Azure DevOps operations in the CLI rather than constructing raw requests
in individual prompts. Add a subcommand for a new endpoint, add a focused
test, and document the command here. Preserve these rules for new operations:

- Read the PAT only from the environment.
- Use HTTP Basic authentication with the PAT through the HTTP client.
- Quote organization, project, work-item-type, and path values.
- Do not log request authorization headers.
- Parse Azure DevOps error bodies so useful `message` text reaches the user.
- Keep output as JSON for reliable use by other tools and LLMs.
