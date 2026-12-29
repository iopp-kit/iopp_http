from __future__ import annotations

import ast
from pathlib import Path

POLICY_ROOT = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "iopp_http"
    / "integration"
    / "governance"
    / "runtime"
    / "policy"
)


def test_policy_module_with_internal_imports_only_uses_policy_package() -> None:
    for path in sorted(POLICY_ROOT.glob("*.py")):
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in ast.walk(tree):
            is_import = isinstance(node, ast.ImportFrom) and node.module
            if is_import and node.module.startswith("iopp_http."):
                assert node.module.startswith(
                    ("iopp_http.policy", "iopp_http.integration.governance.runtime.policy")
                ), f"unexpected internal import in {path.name}: {node.module}"
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name.startswith("iopp_http."):
                        assert alias.name.startswith(
                            ("iopp_http.policy", "iopp_http.integration.governance.runtime.policy")
                        ), f"unexpected internal import in {path.name}: {alias.name}"
