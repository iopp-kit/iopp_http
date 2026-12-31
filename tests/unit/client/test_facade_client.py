"""Public ``iopp_http.client`` resolves via kit facades after ``import iopp_http``."""

from __future__ import annotations


def test_client_public_import_aliases_integration_client() -> None:
    import iopp_http  # noqa: F401 — installs facades
    import iopp_http.client as client
    from iopp_http.integration import client as integration_client

    assert client.apply_path_params is integration_client.apply_path_params
    assert client.parse_rows is integration_client.parse_rows