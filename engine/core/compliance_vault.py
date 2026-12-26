"""Shim: core.compliance_vault -> wallet/compliance_vault.py (original, verbatim)."""
import importlib.util as _ilu
import os as _os

_ROOT = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))
_SPEC = _ilu.spec_from_file_location("a0m_compliance_vault", _os.path.join(_ROOT, "wallet", "compliance_vault.py"))
_MOD = _ilu.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

ComplianceVault = _MOD.ComplianceVault
