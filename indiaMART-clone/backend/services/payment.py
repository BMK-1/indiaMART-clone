def process_payment(payment_info):
    # Simulate payment processing logic
    if payment_info['amount'] <= 0:
        return {"status": "error", "message": "Invalid payment amount."}
    
    # Here you would integrate with a payment gateway
    # For example, using Stripe or PayPal APIs

    # Simulating a successful payment
    return {"status": "success", "message": "Payment processed successfully."}

def refund_payment(transaction_id):
    # Simulate refund processing logic
    if not transaction_id:
        return {"status": "error", "message": "Invalid transaction ID."}
    
    # Here you would integrate with a payment gateway for refunds

    # Simulating a successful refund
    return {"status": "success", "message": "Refund processed successfully."}