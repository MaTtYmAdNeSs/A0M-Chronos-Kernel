"""Shim: core.data_vault -> wallet/data_vault.py (original, verbatim)."""
import importlib.util as _ilu
import os as _os

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
_SPEC = _ilu.spec_from_file_location("a0m_data_vault", _os.path.join(_ROOT, "wallet", "data_vault.py"))
_MOD = _ilu.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

BigDataTokenizationEngine = _MOD.BigDataTokenizationEngine
