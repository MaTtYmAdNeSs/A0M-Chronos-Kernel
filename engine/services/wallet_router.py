"""Shim: services.wallet_router -> wallet/wallet_router.py (original, verbatim).

`engine/main.py` expects `AstraWalletRouter`; the imported module defines
`WalletPayoutRouter`. Both names are exported (alias preserved from the
original Astra-era codebase).
"""
import importlib.util as _ilu
import os as _os

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
_SPEC = _ilu.spec_from_file_location("a0m_wallet_router", _os.path.join(_ROOT, "wallet", "wallet_router.py"))
_MOD = _ilu.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

WalletPayoutRouter = _MOD.WalletPayoutRouter
AstraWalletRouter = WalletPayoutRouter
