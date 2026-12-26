import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path




def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()




def compile_bundle(manifest_path: Path, output_path: Path) -> None:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    collected_sources = []


    for entry in manifest.get("sources", []):
        src_path = Path(entry["path"]).expanduser().resolve()
        if not src_path.exists() or not src_path.is_file():
            raise FileNotFoundError(f"Missing staged source file: {src_path}")


        collected_sources.append({
            "id": entry.get("id", src_path.stem),
            "role": entry.get("role", "config"),
            "path": str(src_path),
            "size_bytes": src_path.stat().st_size,
            "sha256": sha256_file(src_path),
        })


    unified_config = {
        "schema_version": "1.0.0",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "target_device": manifest.get("target_device", {}),
        "network_profile": manifest.get("network_profile", {}),
        "test_harness": {
            "runner": "@DrizzleTestKit",
            "spec_suite": manifest.get("spec_suite", "DevOpsSpecs"),
        },
        "sources": collected_sources,
    }


    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(unified_config, indent=2), encoding="utf-8")
    print(f"[OK] Compiled {len(collected_sources)} sources into {output_path}")




if __name__ == "__main__":
    compile_bundle(Path("build-manifest.json"), Path("dist/system-config.json"))