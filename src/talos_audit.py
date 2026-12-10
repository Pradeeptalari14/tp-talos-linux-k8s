"""Talos Linux Immutable MachineConfig Hardening Verifier."""


def audit_talos_yaml(yaml_text: str) -> dict:
    checks = {
        "debug_disabled": "debug: false" in yaml_text,
        "rbac_enabled": "rbac: true" in yaml_text,
        "kubespan_enabled": "kubespan:" in yaml_text and "enabled: true" in yaml_text,
        "kube_proxy_replaced": "disabled: true" in yaml_text,
    }
    score = int((sum(checks.values()) / len(checks)) * 100)
    return {"score": score, "checks": checks}
