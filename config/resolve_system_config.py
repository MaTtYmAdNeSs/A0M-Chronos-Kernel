import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path




def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()




def resolve_sources(manifest: dict, base_dir: Path) -> tuple[list[dict], list[str]]:
    resolved = []
    missing = []


    for entry in manifest.get("sources", []):
        raw_path = os.path.expandvars(entry.get("path", ""))
        p = Path(raw_path).expanduser()
        if not p.is_absolute():
            p = (base_dir / p).resolve()


        if p.exists() and p.is_file():
            resolved.append({
                "id": entry.get("id", p.stem),
                "role": entry.get("role", "config"),
                "path": str(p),
                "size_bytes": p.stat().st_size,
                "sha256": sha256_file(p),
                "status": "present",
            })
        else:
            missing.append(str(p))
            resolved.append({
                "id": entry.get("id", Path(raw_path).stem or "missing"),
                "role": entry.get("role", "config"),
                "path": str(p),
                "size_bytes": 0,
                "sha256": None,
                "status": "missing",
            })


    return resolved, missing




def main() -> None:
    base_dir = Path.cwd()
    manifest_path = base_dir / "build-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))


    sources, missing = resolve_sources(manifest, base_dir)
    branch = os.environ.get("A0M_BRANCH") or manifest.get("branch", "main")
    target_scope = os.environ.get("A0M_TARGET_SCOPE") or manifest.get("target_scope", "all-devices")


    bundle = {
        "schema_version": manifest.get("schema_version", "1.0.0"),
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "branch": branch,
        "target_scope": target_scope,
        "target_device": manifest.get("target_device", {}),
        "network_profile": manifest.get("network_profile", {}),
        "cryptographic_provenance": manifest.get("cryptographic_provenance", {}),
        "test_harness": manifest.get("test_harness", {
            "runner": "@DrizzleTestKit",
            "spec_suite": "DevOpsSpecs",
            "output_bundle": "dist/system-config.json",
        }),
        "missing_sources": missing,
        "sources": sources,
    }


    out_path = base_dir / manifest.get("test_harness", {}).get("output_bundle", "dist/system-config.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8")


    present_count = sum(1 for s in sources if s["status"] == "present")
    print(f"[OK] Wrote {out_path} ({present_count}/{len(sources)} sources present, {len(missing)} missing)")




if __name__ == "__main__":
    main()