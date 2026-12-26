import time
import json
from google.cloud import pubsub_v1
from core.data_vault import BigDataTokenizationEngine
from core.compliance_vault import ComplianceVault
from services.wallet_router import AstraWalletRouter


subscriber = pubsub_v1.SubscriberClient()
subscription_path = subscriber.subscription_path("YOUR_GCP_PROJECT_ID", "bigdata-monetization-worker-sub")


# Instantiation of compliant calculation and financial systems
processor = BigDataTokenizationEngine()
vault = ComplianceVault()
router = AstraWalletRouter()


def callback(message: pubsub_v1.subscriber.message.Message) -> None:
    """
    Callback function that processes decoupled data events popped from Pub/Sub.
    """
    try:
        # 1. Extract streamed metadata manifest
        manifest_data = json.loads(message.data.decode("utf-8"))
        tracking_id = f"WORKER_TXN_{message.message_id}"
        
        # 2. Execute Big Data metric mapping: Bytes -> Tokens -> Verified Crypto -> USD Value
        monetization_matrix = processor.process_data_payload(
            total_bytes=manifest_data["total_bytes"],
            system_integrity_hash=manifest_data["integrity_hash"]
        )
        
        payout_usd = monetization_matrix["settlement_valuation"]["liquidation_value_usd"]
        
        # 3. Enforce HIPAA field-level encryption on isolated user credentials
        secured_pii = vault.secure_pii(manifest_data["sensitive_user_pii"], tracking_id)
        
        # 4. Invoke Astra API rails to push currency liquidity out to destination wallets
        astra_receipt = router.route_wallet_settlement(
            channel=manifest_data["payout_channel"],
            user_intent_id=manifest_data["user_intent_id"],
            amount_usd=payout_usd
        )
        
        print(f"[SUCCESS] Processed {manifest_data['total_bytes']} bytes. Cleared {payout_usd} USD via Astra.")
        
        # Acknowledge the message to remove it permanently from the active Pub/Sub queue
        message.ack()
        
    except Exception as error:
        print(f"[FAILURE] Worker pipeline error encountered during execution block: {str(error)}")
        # Nack the message so it is put back into the subscription pool to be tried again safely
        message.nack()


if __name__ == "__main__":
    print("[RUNNING] Initializing asynchronous data monetization stream listener...")
    streaming_pull_future = subscriber.subscribe(subscription_path, callback=callback)
    
    # Wrap in execution block to maintain streaming listener thread alive indefinitely
    with subscriber:
        try:
            streaming_pull_future.result()
        except KeyboardInterrupt:
            streaming_pull_future.cancel()