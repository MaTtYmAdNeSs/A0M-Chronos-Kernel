"""A0M Chronos kernel — `core` package shims.

engine/main.py (imported verbatim from Drive) imports its service modules from
`core.*`. In the merged monorepo those modules live at:

  engine/neural_codec.py        -> core.neural_codec
  wallet/compliance_vault.py    -> core.compliance_vault
  wallet/data_vault.py          -> core.data_vault

These shims re-export the original classes unchanged.
"""
