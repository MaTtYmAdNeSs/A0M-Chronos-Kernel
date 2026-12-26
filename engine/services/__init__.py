"""A0M Chronos kernel — `services` package shims.

engine/main.py imports `services.wallet_router.AstraWalletRouter`; the original
module lives at wallet/wallet_router.py and defines WalletPayoutRouter.
This shim re-exports it under the historical name.
"""
