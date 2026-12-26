"""A0M-Chronos-Kernel bridge service (authored kernel-merge glue, 2026-12-25).

Mounts the ORIGINAL Chronos microkernel (engine/chronos_engine.py — imported
verbatim from Google Drive) and adds the endpoints the app layer's ChronosBridge
expects. The original engine module is never modified.

Run (Termux):  CHRONOS_PORT=7700 python3 engine/bridge_service.py
"""
import os
import sys

ENGINE_DIR = os.path.dirname(os.path.abspath(__file__))
if ENGINE_DIR not in sys.path:
    sys.path.insert(0, ENGINE_DIR)

import chronos_engine  # noqa: E402  (original engine, imported verbatim)
from fastapi import FastAPI  # noqa: E402

bridge = FastAPI(
    title="A0M Chronos Kernel Bridge",
    version="5.3.0",
    description="App-layer bridge over the Chronos A0M Dynamic IP Microkernel Engine.",
)

# Original engine mounted under /engine/* (its /docs live at /engine/docs)
bridge.mount("/engine", chronos_engine.app)


@bridge.get("/api/v1/health", tags=["Kernel"])
async def health():
    """Loopback health probe used by the arcade home screen (ChronosBridge)."""
    return {
        "status": "ONLINE",
        "kernel": "A0M-Chronos-Kernel",
        "engine": f"chronos_engine.py {chronos_engine.app.version}",
        "seedname": "A0M Captivate Systems",
        "registry": chronos_engine.REGISTRY_DOMAIN,
        "hardware_profile": "A0M_DUAL_1024",
        "bridge_port": int(os.getenv("CHRONOS_PORT", "7700")),
        "compliance_header": "X-Drender-Key",
    }


@bridge.get("/api/v1/status", tags=["Kernel"])
async def status():
    return {
        "engine_routes": len(chronos_engine.app.routes),
        "settlement_endpoint": "POST /engine/api/v1/monetization/mint",
        "engine_docs": "/engine/docs",
        "kernel_docs": "/docs",
        "drm_subsystem": "androidExoplayer.DRM",
        "cloud_network": "androidwireless",
        "cloud_database": "Google_Chronos_Cloud_Database",
    }


app = bridge

if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("CHRONOS_PORT", "7700"))
    # Loopback only — the app layer connects from the same device.
    uvicorn.run(app, host="127.0.0.1", port=port)
