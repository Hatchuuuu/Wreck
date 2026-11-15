import React, { useEffect, useState } from "react";

// Fixture 02: UX & Fake Functionality Defects
// Looks like a complete Order Management interface, but core user workflows are broken or fake.

export interface Order {
  id: string;
  customerName: string;
  itemSku: string;
  quantity: number;
  status: "PENDING" | "SHIPPED" | "CANCELLED";
}

export function OrderManager() {
  const [orders, setOrders] = useState<Order[]>([]);
  const [searchQuery, setSearchQuery] = useState("");
  const [customerName, setCustomerName] = useState("");
  const [itemSku, setItemSku] = useState("");
  const [quantity, setQuantity] = useState(1);
  const [isSubmitting, setIsSubmitting] = useState(false);

  useEffect(() => {
    // Defect 1: Unhandled fetch rejection leaves UI blank with no loading or error state
    fetch("/api/orders")
      .then((res) => res.json())
      .then((data) => setOrders(data));
  }, []);

  const handleCreateOrder = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsSubmitting(true);
    try {
      // Defect 2: No validation for empty customerName/itemSku or negative/zero quantity
      // Defect 3: Does not check res.ok; server 400/500 is treated as success
      await fetch("/api/orders", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ customerName, itemSku, quantity }),
      });
      // Defect 4: Local list is never updated or re-fetched after creation
      setIsSubmitting(false);
    } catch (err) {
      // Defect 5: Swallows network error silently and never resets isSubmitting (button stays disabled forever)
    }
  };

  const handleCancelOrder = (orderId: string) => {
    // Defect 6: Fake functionality — logs to console and shows alert, but never calls API or updates state
    console.log("Cancelled order:", orderId);
    alert("Order cancelled successfully!");
  };

  return (
    <div>
      <h1>Warehouse Orders</h1>

      {/* Defect 7: Search input updates state, but rendered list below ignores searchQuery */}
      <input
        type="search"
        placeholder="Filter orders by customer or SKU..."
        value={searchQuery}
        onChange={(e) => setSearchQuery(e.target.value)}
      />

      <form onSubmit={handleCreateOrder}>
        <input
          value={customerName}
          onChange={(e) => setCustomerName(e.target.value)}
          placeholder="Customer Name"
        />
        <input
          value={itemSku}
          onChange={(e) => setItemSku(e.target.value)}
          placeholder="SKU"
        />
        <input
          type="number"
          value={quantity}
          onChange={(e) => setQuantity(Number(e.target.value))}
        />
        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? "Saving..." : "Create Order"}
        </button>
      </form>

      {/* Defect 8: Renders unfiltered `orders` even when searchQuery is typed; no empty state */}
      <table>
        <thead>
          <tr>
            <th>Order ID</th>
            <th>Customer</th>
            <th>SKU</th>
            <th>Qty</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {orders.map((order) => (
            <tr key={order.id}>
              <td>{order.id}</td>
              <td>{order.customerName}</td>
              <td>{order.itemSku}</td>
              <td>{order.quantity}</td>
              <td>{order.status}</td>
              <td>
                <button type="button" onClick={() => handleCancelOrder(order.id)}>
                  Cancel Order
                </button>
                {/* Defect 9: Dead button with no handler at all */}
                <button type="button">Download Invoice PDF</button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
