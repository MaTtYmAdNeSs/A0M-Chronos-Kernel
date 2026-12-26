"""Shim: core.neural_codec -> engine/neural_codec.py (original, verbatim)."""
import importlib.util as _ilu
import os as _os

_ENGINE = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))
_SPEC = _ilu.spec_from_file_location("a0m_neural_codec", _os.path.join(_ENGINE, "neural_codec.py"))
_MOD = _ilu.module_from_spec(_SPEC)
_SPEC.loader.exec_module(_MOD)

SymbionumericCodec = _MOD.SymbionumericCodec
