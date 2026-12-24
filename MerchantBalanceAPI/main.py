
import os

import psycopg
from fastapi import FastAPI, HTTPException


app = FastAPI(
    title="Merchant Balance API",
    description="An API for retrieving merchant account balances",
    version="1.0.0"
)


def get_db_connection():
    """Connect to the PostgreSQL database."""
    return psycopg.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "5433")),
        dbname=os.getenv("DB_NAME", "merchant_db"),
        user=os.getenv("DB_USER", "merchant_user"),
        password=os.getenv("DB_PASSWORD", "MerchantPass2026"),
        connect_timeout=5
    )


@app.get("/")
def home():
    """Check whether the API is running."""
    return {
        "status": "success",
        "message": "Merchant Balance API is running"
    }


@app.get("/api/v1/merchants/{account_id}/balance")
def get_merchant_balance(account_id: str):
    """Retrieve a merchant's balance from PostgreSQL."""

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    """
                    SELECT account_id, merchant_name, currency, balance
                    FROM merchant_balances
                    WHERE account_id = %s
                    """,
                    (account_id,)
                )

                account = cursor.fetchone()

    except psycopg.Error as e:
        print("Database error:", repr(e))
        raise HTTPException(
            status_code=503,
            detail="Database temporarily unavailable"
        ) from e

    if account is None:
        raise HTTPException(
            status_code=404,
            detail="Merchant account not found"
        )

    return {
        "status": "success",
        "message": "Balance retrieved successfully",
        "data": {
            "account_id": account[0],
            "merchant_name": account[1],
            "currency": account[2],
            "balance": float(account[3])
        }
    }
