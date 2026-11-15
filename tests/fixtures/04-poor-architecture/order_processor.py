"""
Fixture 04: Poor Architecture, Coupled Responsibilities, and Vacuous Tests
"""

import sqlite3
import urllib.request
import json


def handle_checkout_request(raw_json_body: str, db_path: str = "store.db") -> dict:
    """
    Defect ARCH-1: God function mixing JSON parsing, pricing business rules,
    direct SQLite schema/queries without transaction safety, external HTTP payment calls,
    and HTML email formatting in one tightly coupled routine.
    """
    payload = json.loads(raw_json_body)
    user_email = payload["email"]
    items = payload["items"]
    coupon = payload.get("coupon")

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    total_cents = 0
    for item in items:
        sku = item["sku"]
        qty = item["qty"]
        row = cursor.execute(
            "SELECT price_cents, stock FROM products WHERE sku = ?", (sku,)
        ).fetchone()
        price_cents, stock = row[0], row[1]

        # Defect ARCH-2: Duplicated, inconsistent discount calculation (see calculate_cart_preview below)
        if coupon == "SAVE10" and price_cents * qty > 10000:
            line_total = int(price_cents * qty * 0.90)
        else:
            line_total = price_cents * qty
        total_cents += line_total

        # Defect ARCH-3: Mutates and commits inventory BEFORE charging payment;
        # if payment fails on item 2 or during HTTP call, inventory is permanently lost.
        cursor.execute(
            "UPDATE products SET stock = ? WHERE sku = ?", (stock - qty, sku)
        )
        conn.commit()

    # External network call inside DB connection scope with no timeout
    req = urllib.request.Request(
        "https://payments.example.invalid/charge",
        data=json.dumps({"email": user_email, "amount_cents": total_cents}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        payment_result = json.loads(resp.read().decode("utf-8"))

    conn.close()

    html_receipt = f"<html><body><h1>Thanks {user_email}</h1><p>Charged: {total_cents}</p></body></html>"
    return {"status": "ok", "charged_cents": total_cents, "receipt_html": html_receipt, "payment": payment_result}


def calculate_cart_preview(items: list[dict], coupon: str | None = None) -> int:
    """
    Defect ARCH-2 (continued): Duplicated discount logic uses `>= 10000` instead of `> 10000`
    and rounds via float `round()`, causing preview totals to diverge from checkout totals.
    """
    total = 0
    for item in items:
        subtotal = item["price_cents"] * item["qty"]
        if coupon == "SAVE10" and subtotal >= 10000:
            subtotal = round(subtotal * 0.9)
        total += subtotal
    return total
