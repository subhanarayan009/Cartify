import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../services/api";
import { isLoggedIn, getUser } from "../autho/autho";
import "../styles/cart.css";

function Cart() {
  const navigate = useNavigate();
  const [cartItems, setCartItems] = useState([]);

  // Fetch cart
  const fetchCart = () => {
    const user = getUser();

    API.get(`cart/view/?user=${user.user_id}`)
      .then((res) => setCartItems(res.data))
      .catch((err) => console.log("Cart fetch error:", err));
  };

  // Protect route
  useEffect(() => {
    if (!isLoggedIn()) {
      alert("Login required");
      navigate("/login");
      return;
    }

    fetchCart();
  }, []);

  // Remove item
  const removeItem = (id) => {
    API.delete(`cart/remove/${id}/`)
      .then(() => fetchCart())
      .catch((err) => console.log(err));
  };

  // Update quantity
  const updateQuantity = (id, quantity) => {
    if (quantity < 1) return;

    API.put(`cart/update/${id}/`, {
      quantity: quantity,
    })
      .then(() => fetchCart())
      .catch((err) => console.log(err));
  };

  // Place order
 const placeOrder = () => {
  const user = getUser();

  API.post("order/place/", {
    user: user.user_id,
  })
    .then((res) => {
      alert("Order placed successfully");
      fetchCart();
    })
    .catch((err) => {
      console.log(err.response.data);
      alert(err.response.data.message);
    });
};

  // Total price
  const totalPrice = cartItems.reduce(
    (total, item) =>
      total + item.product_price * item.quantity,
    0
  );

  return (
    <div className="cart-container">
      <h1>Your Cart</h1>

      {cartItems.length === 0 ? (
        <p className="empty-cart">Cart is empty</p>
      ) : (
        <>
          {cartItems.map((item) => (
            <div className="cart-item" key={item.id}>
              <img
                src={`http://127.0.0.1:8000${item.product_image}`}
                alt={item.product_name}
                className="cart-image"
              />

              <div className="cart-details">
                <h3>{item.product_name}</h3>
                <p>Price: ₹{item.product_price}</p>
                <p>Stock: {item.product_stock}</p>

                <div className="quantity-controls">
                  <button
                    onClick={() =>
                      updateQuantity(item.id, item.quantity - 1)
                    }
                    disabled={item.quantity <= 1}
                  >
                    -
                  </button>

                  <span>{item.quantity}</span>

                  <button
                    onClick={() =>
                      updateQuantity(item.id, item.quantity + 1)
                    }
                  >
                    +
                  </button>
                </div>

                <button
                  className="remove-btn"
                  onClick={() => removeItem(item.id)}
                >
                  Remove
                </button>
              </div>
            </div>
          ))}

          <h2 className="cart-total">
            Total: ₹{totalPrice}
          </h2>

          <button
            className="order-btn"
            onClick={placeOrder}
          >
            Place Order
          </button>
        </>
      )}
    </div>
  );
}

export default Cart;