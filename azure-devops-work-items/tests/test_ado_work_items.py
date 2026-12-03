from __future__ import annotations

import base64
import importlib.util
from pathlib import Path

import httpx
import pytest

SCRIPT = Path(__file__).parents[1] / "scripts" / "ado_work_items.py"
SPEC = importlib.util.spec_from_file_location("ado_work_items", SCRIPT)
assert SPEC and SPEC.loader
ado = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(ado)


def test_get_item_encodes_fields_and_authenticates():
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/contoso/_apis/wit/workitems/42"
        assert request.url.params["fields"] == "System.Id,System.Title"
        assert request.url.params["api-version"] == "7.1"
        expected = base64.b64encode(b":secret").decode()
        assert request.headers["Authorization"] == f"Basic {expected}"
        return httpx.Response(200, json={"id": 42})

    client = ado.AdoClient(
        "contoso",
        "Fabrikam",
        "secret",
        transport=httpx.MockTransport(handler),
    )
    assert client.get_item(42, "System.Id,System.Title", None) == {"id": 42}
    client.close()


def test_create_builds_json_patch_and_encodes_project_and_type():
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.raw_path == (
            b"/contoso/Project%20One/_apis/wit/workitems/$Bug?api-version=7.1"
        )
        assert request.headers["Content-Type"] == "application/json-patch+json"
        assert request.read() == (
            b'[{"op":"add","path":"/fields/System.Title","value":"Fix checkout"}]'
        )
        return httpx.Response(200, json={"id": 9})

    client = ado.AdoClient(
        "contoso",
        "Project One",
        "secret",
        transport=httpx.MockTransport(handler),
    )
    assert client.create("Bug", {"System.Title": "Fix checkout"}) == {"id": 9}
    client.close()


def test_error_uses_azure_message():
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            401,
            request=request,
            json={"message": "The token is invalid."},
        )

    client = ado.AdoClient(
        "contoso",
        "Fabrikam",
        "secret",
        transport=httpx.MockTransport(handler),
    )
    with pytest.raises(ado.CliError, match=r"HTTP 401: The token is invalid"):
        client.get_item(1, None, None)
    client.close()


def test_field_values_decode_json_scalars_and_keep_strings():
    assert ado._field_values(
        [
            "Microsoft.VSTS.Common.Priority=1",
            "Custom.Enabled=true",
            "System.Title=Fix checkout",
        ]
    ) == {
        "Microsoft.VSTS.Common.Priority": 1,
        "Custom.Enabled": True,
        "System.Title": "Fix checkout",
    }


def test_operations_json_must_be_an_array(tmp_path: Path):
    path = tmp_path / "operations.json"
    path.write_text('{"op":"add"}', encoding="utf-8")
    args = ado.build_parser().parse_args(
        ["--organization", "contoso", "update", "1", "--operations-json", f"@{path}"]
    )

    with pytest.raises(ado.CliError, match="must be an array"):
        ado._operations_from_args(args)
