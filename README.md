# Talos Linux Immutable Kubernetes OS Studio

> Generate zero-SSH, API-only immutable Kubernetes cluster configurations with talosctl gRPC mTLS, declarative machineconfig patches, KubeSpan WireGuard mesh, and atomic A/B OS upgrades.

- **Live Interactive Studio**: https://talaripradeep.info/tools/talos-linux-k8s/
- **Production Study Guide**: https://talaripradeep.info/tools/talos-linux-k8s/learn.html
- **Visual Flow Workspace**: https://talaripradeep.info/studios/flow/?studio=talos-linux-k8s
- **Portfolio Hub (360 Studios)**: https://talaripradeep.info/studios/

## Quickstart & Local Verification

```bash
git clone https://github.com/Pradeeptalari14/tp-talos-linux-k8s.git
cd tp-talos-linux-k8s
python3 -m pip install pytest
PYTHONPATH=. pytest -v
```

## Security & Governance
- 100% SHA-pinned GitHub Actions CI (`persist-credentials: false`, least-privilege `contents: read`, job timeouts)
- Dependabot alerts & automated security updates enabled
- Real-time telemetry & interactive sandbox available in the live studio above
