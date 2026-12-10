import pathlib
from src.talos_audit import audit_talos_yaml


def test_talos_machineconfig_scores_100():
    text = pathlib.Path("talos_machineconfig.yaml").read_text()
    res = audit_talos_yaml(text)
    assert res["score"] == 100
    assert all(res["checks"].values())
