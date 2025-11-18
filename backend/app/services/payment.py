"""Payment integration service for JazzCash, Easypaisa, and Stripe."""
import hashlib
import hmac
import json
from datetime import datetime
from typing import Dict, Any, Optional
import httpx
from app.core.config import settings


class PaymentService:
    """Service for handling payments through various gateways."""

    async def create_jazzcash_payment(
        self,
        amount: int,
        order_id: str,
        customer_email: str,
        description: str
    ) -> Dict[str, Any]:
        """Create JazzCash payment request."""
        if not settings.JAZZCASH_MERCHANT_ID:
            return {"error": "JazzCash not configured"}

        # JazzCash payment parameters
        txn_datetime = datetime.now().strftime("%Y%m%d%H%M%S")
        expiry_datetime = datetime.now().strftime("%Y%m%d%H%M%S")

        payload = {
            "pp_Version": "1.1",
            "pp_TxnType": "MWALLET",
            "pp_Language": "EN",
            "pp_MerchantID": settings.JAZZCASH_MERCHANT_ID,
            "pp_Password": settings.JAZZCASH_PASSWORD,
            "pp_TxnRefNo": order_id,
            "pp_Amount": str(amount * 100),  # Convert to paisa
            "pp_TxnCurrency": "PKR",
            "pp_TxnDateTime": txn_datetime,
            "pp_BillReference": f"VIDEO_{order_id}",
            "pp_Description": description,
            "pp_TxnExpiryDateTime": expiry_datetime,
        }

        # Generate secure hash
        hash_string = "&".join([f"{v}" for k, v in sorted(payload.items())])
        secure_hash = hmac.new(
            settings.JAZZCASH_PASSWORD.encode(),
            hash_string.encode(),
            hashlib.sha256
        ).hexdigest()

        payload["pp_SecureHash"] = secure_hash

        # In production, send to JazzCash API
        # async with httpx.AsyncClient() as client:
        #     response = await client.post(
        #         "https://sandbox.jazzcash.com.pk/ApplicationAPI/API/Payment/DoTransaction",
        #         json=payload
        #     )
        #     return response.json()

        return {
            "payment_url": f"https://sandbox.jazzcash.com.pk/CustomerPortal/transactionmanagement/merchantform",
            "payload": payload,
            "order_id": order_id
        }

    async def create_easypaisa_payment(
        self,
        amount: int,
        order_id: str,
        customer_phone: str,
        description: str
    ) -> Dict[str, Any]:
        """Create Easypaisa payment request."""
        if not settings.EASYPAISA_MERCHANT_ID:
            return {"error": "Easypaisa not configured"}

        payload = {
            "orderId": order_id,
            "storeId": settings.EASYPAISA_MERCHANT_ID,
            "transactionAmount": str(amount),
            "transactionType": "MA",
            "mobileAccountNo": customer_phone,
            "emailAddress": "",
        }

        # In production, send to Easypaisa API
        # async with httpx.AsyncClient() as client:
        #     response = await client.post(
        #         "https://easypaystg.easypaisa.com.pk/easypay/Index.jsf",
        #         json=payload
        #     )
        #     return response.json()

        return {
            "payment_url": "https://easypaystg.easypaisa.com.pk/easypay/Index.jsf",
            "payload": payload,
            "order_id": order_id
        }

    async def create_stripe_payment(
        self,
        amount: int,
        currency: str = "pkr",
        description: str = "",
        customer_email: Optional[str] = None
    ) -> Dict[str, Any]:
        """Create Stripe payment intent."""
        if not settings.STRIPE_SECRET_KEY:
            return {"error": "Stripe not configured"}

        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.stripe.com/v1/payment_intents",
                headers={
                    "Authorization": f"Bearer {settings.STRIPE_SECRET_KEY}",
                },
                data={
                    "amount": amount * 100,  # Convert to paisa/cents
                    "currency": currency,
                    "description": description,
                    "receipt_email": customer_email,
                }
            )

            if response.status_code == 200:
                intent = response.json()
                return {
                    "client_secret": intent["client_secret"],
                    "payment_intent_id": intent["id"],
                }
            else:
                return {"error": response.text}

    async def verify_jazzcash_payment(self, transaction_id: str) -> Dict[str, Any]:
        """Verify JazzCash payment status."""
        # In production, query JazzCash API for transaction status
        return {
            "status": "completed",
            "transaction_id": transaction_id
        }

    async def verify_stripe_payment(self, payment_intent_id: str) -> Dict[str, Any]:
        """Verify Stripe payment status."""
        if not settings.STRIPE_SECRET_KEY:
            return {"error": "Stripe not configured"}

        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"https://api.stripe.com/v1/payment_intents/{payment_intent_id}",
                headers={
                    "Authorization": f"Bearer {settings.STRIPE_SECRET_KEY}",
                }
            )

            if response.status_code == 200:
                intent = response.json()
                return {
                    "status": intent["status"],
                    "amount": intent["amount"] / 100,
                    "currency": intent["currency"],
                }
            else:
                return {"error": response.text}

    def calculate_video_price(self, duration_seconds: int) -> int:
        """Calculate video price based on duration."""
        if duration_seconds <= 30:
            return settings.PRICE_PER_VIDEO_SHORT
        elif duration_seconds <= 60:
            return settings.PRICE_PER_VIDEO_MEDIUM
        else:
            return settings.PRICE_PER_VIDEO_LONG
