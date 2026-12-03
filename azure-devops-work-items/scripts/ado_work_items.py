# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "httpx>=0.28,<1",
# ]
# ///

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlencode

import httpx

API_VERSION = "7.1"


class CliError(Exception):
    pass


class AdoClient:
    def __init__(
        self,
        organization: str,
        project: str | None,
        token: str,
        *,
        timeout: float = 30.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        if not organization:
            raise CliError("An Azure DevOps organization is required.")
        self.base_url = self._organization_url(organization)
        self.project = project
        self.client = httpx.Client(
            auth=("", token),
            headers={
                "Accept": "application/json",
                "User-Agent": "ado-work-items-skill",
            },
            timeout=timeout,
            transport=transport,
        )

    @staticmethod
    def _organization_url(value: str) -> str:
        if value.startswith(("http://", "https://")):
            return value.rstrip("/")
        return f"https://dev.azure.com/{quote(value, safe='')}"

    def close(self) -> None:
        self.client.close()

    def request(
        self,
        method: str,
        path: str,
        *,
        project_scoped: bool = True,
        body: Any | None = None,
        query: dict[str, Any] | None = None,
        media_type: str | None = None,
    ) -> Any:
        prefix = self.base_url
        if project_scoped:
            if not self.project:
                raise CliError(
                    "An Azure DevOps project is required for this operation."
                )
            prefix += f"/{quote(self.project, safe='')}"

        parameters = {"api-version": API_VERSION}
        if query:
            parameters.update(
                {key: value for key, value in query.items() if value is not None}
            )
        url = f"{prefix}/{path.lstrip('/')}?{urlencode(parameters)}"

        try:
            headers = {"Content-Type": media_type} if media_type else None
            response = self.client.request(method, url, json=body, headers=headers)
            response.raise_for_status()
        except httpx.HTTPStatusError as error:
            detail = _azure_error_message(error.response)
            raise CliError(
                f"Azure DevOps returned HTTP {error.response.status_code}: {detail}"
            ) from error
        except httpx.RequestError as error:
            raise CliError(f"Azure DevOps request failed: {error}") from error

        if response.status_code == 204 or not response.content:
            return None
        try:
            return response.json()
        except json.JSONDecodeError as error:
            raise CliError("Azure DevOps returned a non-JSON response.") from error

    def get_item(self, item_id: int, fields: str | None, expand: str | None) -> Any:
        return self.request(
            "GET",
            f"_apis/wit/workitems/{item_id}",
            project_scoped=False,
            query={"fields": fields, "$expand": expand},
        )

    def query(self, wiql: str) -> Any:
        return self.request("POST", "_apis/wit/wiql", body={"query": wiql})

    def create(self, work_item_type: str, fields: dict[str, Any]) -> Any:
        operations = [
            {"op": "add", "path": f"/fields/{name}", "value": value}
            for name, value in fields.items()
        ]
        return self.request(
            "POST",
            f"_apis/wit/workitems/${quote(work_item_type, safe='')}",
            body=operations,
            media_type="application/json-patch+json",
        )

    def update(
        self,
        item_id: int,
        operations: list[dict[str, Any]],
        *,
        bypass_rules: bool,
        suppress_notifications: bool,
    ) -> Any:
        query: dict[str, Any] = {}
        if bypass_rules:
            query["bypassRules"] = "true"
        if suppress_notifications:
            query["suppressNotifications"] = "true"
        return self.request(
            "PATCH",
            f"_apis/wit/workitems/{item_id}",
            project_scoped=False,
            body=operations,
            query=query,
            media_type="application/json-patch+json",
        )


def _azure_error_message(response: httpx.Response) -> str:
    try:
        body = response.json()
    except json.JSONDecodeError:
        text = response.text.strip()
        return text[:500] if text else "No error details were returned."

    if isinstance(body, dict):
        for key in ("message", "value"):
            if isinstance(body.get(key), str):
                return body[key]
        if isinstance(body.get("error"), dict):
            message = body["error"].get("message")
            if isinstance(message, str):
                return message
    return json.dumps(body, separators=(",", ":"))[:500]


def _read_json(value: str, label: str) -> Any:
    if value.startswith("@"):
        path = Path(value[1:])
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as error:
            raise CliError(f"Could not read {label} file {path}: {error}") from error
    else:
        text = value
    try:
        return json.loads(text)
    except json.JSONDecodeError as error:
        raise CliError(f"{label} is not valid JSON: {error.msg}") from error


def _field_values(values: list[str]) -> dict[str, Any]:
    fields: dict[str, Any] = {}
    for item in values:
        if "=" not in item:
            raise CliError(f"Field must use reference-name=value syntax: {item!r}")
        name, raw_value = item.split("=", 1)
        if not name:
            raise CliError(f"Field name cannot be empty: {item!r}")
        try:
            fields[name] = json.loads(raw_value)
        except json.JSONDecodeError:
            fields[name] = raw_value
    return fields


def _fields_from_args(args: argparse.Namespace) -> dict[str, Any]:
    fields: dict[str, Any] = {}
    if args.fields_json:
        value = _read_json(args.fields_json, "fields")
        if not isinstance(value, dict):
            raise CliError("fields JSON must be an object.")
        fields.update(value)
    fields.update(_field_values(args.field))
    return fields


def _operations_from_args(args: argparse.Namespace) -> list[dict[str, Any]]:
    if args.operations_json:
        operations = _read_json(args.operations_json, "operations")
        if not isinstance(operations, list):
            raise CliError("operations JSON must be an array.")
        return operations

    fields = _fields_from_args(args)
    return [
        {"op": "add", "path": f"/fields/{name}", "value": value}
        for name, value in fields.items()
    ]


def _add_field_options(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--fields-json",
        help="JSON object of field reference names to values, or @file path",
    )
    parser.add_argument(
        "--field",
        action="append",
        default=[],
        metavar="REFERENCE_NAME=VALUE",
        help="Field to set; repeat for multiple fields",
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Call Azure DevOps work-item REST APIs without exposing a PAT."
    )
    parser.add_argument(
        "--organization",
        default=os.environ.get("ADO_ORGANIZATION")
        or os.environ.get("ado_organization"),
        help="Organization name or URL (default: ADO_ORGANIZATION)",
    )
    parser.add_argument(
        "--project",
        default=os.environ.get("ADO_PROJECT") or os.environ.get("ado_project"),
        help="Project name or ID (default: ADO_PROJECT)",
    )
    parser.add_argument(
        "--timeout", type=float, default=30.0, help="Request timeout in seconds"
    )
    parser.add_argument("--compact", action="store_true", help="Emit compact JSON")
    subparsers = parser.add_subparsers(dest="command", required=True)

    get_parser = subparsers.add_parser("get", help="Get one or more work items")
    get_parser.add_argument("ids", type=int, nargs="+")
    get_parser.add_argument("--fields", help="Comma-separated field reference names")
    get_parser.add_argument(
        "--expand",
        choices=("none", "relations", "fields", "links", "all"),
        help="Additional item data to expand",
    )

    query_parser = subparsers.add_parser("query", help="Run a WIQL query")
    query_source = query_parser.add_mutually_exclusive_group(required=True)
    query_source.add_argument("--wiql")
    query_source.add_argument("--wiql-file", type=Path)

    create_parser = subparsers.add_parser("create", help="Create a work item")
    create_parser.add_argument("--type", required=True, dest="work_item_type")
    _add_field_options(create_parser)

    update_parser = subparsers.add_parser("update", help="Update a work item")
    update_parser.add_argument("id", type=int)
    _add_field_options(update_parser)
    update_parser.add_argument(
        "--operations-json",
        help="JSON Patch operation array, or @file path",
    )
    update_parser.add_argument("--bypass-rules", action="store_true")
    update_parser.add_argument("--suppress-notifications", action="store_true")

    subparsers.add_parser("list-types", help="List project work-item types")
    subparsers.add_parser("list-fields", help="List organization work-item fields")

    updates_parser = subparsers.add_parser("updates", help="List work-item revisions")
    updates_parser.add_argument("id", type=int)

    comments_parser = subparsers.add_parser("comments", help="List work-item comments")
    comments_parser.add_argument("id", type=int)

    comment_parser = subparsers.add_parser(
        "add-comment", help="Add a work-item comment"
    )
    comment_parser.add_argument("id", type=int)
    comment_parser.add_argument("--text", required=True)

    return parser


def execute(args: argparse.Namespace, client: AdoClient) -> Any:
    if args.command == "get":
        return [
            client.get_item(item_id, args.fields, args.expand) for item_id in args.ids
        ]
    if args.command == "query":
        if args.wiql_file:
            try:
                wiql = args.wiql_file.read_text(encoding="utf-8")
            except OSError as error:
                raise CliError(
                    f"Could not read WIQL file {args.wiql_file}: {error}"
                ) from error
        else:
            wiql = args.wiql
        return client.query(wiql)
    if args.command == "create":
        fields = _fields_from_args(args)
        if not fields:
            raise CliError("create requires at least one --field or --fields-json.")
        return client.create(args.work_item_type, fields)
    if args.command == "update":
        operations = _operations_from_args(args)
        if not operations:
            raise CliError("update requires at least one field or --operations-json.")
        return client.update(
            args.id,
            operations,
            bypass_rules=args.bypass_rules,
            suppress_notifications=args.suppress_notifications,
        )
    if args.command == "list-types":
        return client.request("GET", "_apis/wit/workitemtypes")
    if args.command == "list-fields":
        return client.request("GET", "_apis/wit/fields", project_scoped=False)
    if args.command == "updates":
        return client.request(
            "GET",
            f"_apis/wit/workitems/{args.id}/updates",
            project_scoped=False,
        )
    if args.command == "comments":
        return client.request(
            "GET",
            f"_apis/wit/workitems/{args.id}/comments",
            project_scoped=True,
        )
    if args.command == "add-comment":
        return client.request(
            "POST",
            f"_apis/wit/workitems/{args.id}/comments",
            project_scoped=True,
            body={"text": args.text},
        )
    raise CliError(f"Unsupported command: {args.command}")


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    token = os.environ.get("ADO_TOKEN") or os.environ.get("ado_token")
    if not token:
        parser.error(
            "ADO_TOKEN or ado_token is not set; provide a PAT through the environment only"
        )
    if not args.organization:
        parser.error(
            "an organization is required via --organization or ADO_ORGANIZATION"
        )
    if args.timeout <= 0:
        parser.error("--timeout must be greater than zero")

    try:
        client = AdoClient(
            args.organization,
            args.project,
            token,
            timeout=args.timeout,
        )
        try:
            result = execute(args, client)
        finally:
            client.close()
    except CliError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    indent = None if args.compact else 2
    print(json.dumps(result, indent=indent, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
