import { useEffect, useState } from "react";
import API from "../services/api";
import { getUser, isLoggedIn } from "../autho/autho";
import { useNavigate } from "react-router-dom";
import "../styles/Order.css";

function Orders() {
  const [orders, setOrders] = useState([]);

  useEffect(() => {
    const user = getUser();

    API.get(`order/view/?user=${user.user_id}`)
      .then((res) => {
        console.log("Orders:", res.data);
        setOrders(res.data);
      })
      .catch((err) => console.log(err));
  }, []);

  return (
    <div className="orders-container">
      <h1>My Orders</h1>

      {orders.length === 0 ? (
        <p>No orders found</p>
      ) : (
        orders.map((order) => (
          <div key={order.id} className="order-card">
            <h3>Order #{order.id}</h3>

            <p>
              <strong>Total Amount:</strong> ₹{order.total_amount}
            </p>

            <div className="order-items">
              <h4>Items:</h4>

              {order.items && order.items.length > 0 ? (
                order.items.map((item) => (
                  <div key={item.id} className="order-item">
                    <p>
                      <strong>{item.product_name}</strong>
                    </p>

                    <p>Quantity: {item.quantity}</p>

                    <p>Price: ₹{item.price_at_time}</p>

                    <p>
                      Total: ₹
                      {item.quantity * item.price_at_time}
                    </p>
                  </div>
                ))
              ) : (
                <p>No items found</p>
              )}
            </div>
          </div>
        ))
      )}
    </div>
  );
}

export default Orders;