import { useEffect, useState } from "react";
import API from "../services/api";
import { getUser, isLoggedIn } from "../autho/autho";
import "../styles/Home.css";

function Home() {
  const [products, setProducts] = useState([]);

  useEffect(() => {
    API.get("products/")
      .then((res) => {
        console.log("Products:", res.data);
        setProducts(res.data);
      })
      .catch((err) => {
        console.error("Error fetching products:", err);
      });
  }, []);

  const addToCart = (productId) => {
    if (!isLoggedIn()) {
      alert("Please login to add to cart");
      return;
    }

    const user = getUser();

    API.post("cart/add/", {
      user: user.user_id,
      product: productId,
      quantity: 1,
    })
      .then(() => alert("Added to cart"))
      .catch((err) => {
        console.error(err);
        alert("Failed to add to cart");
      });
  };

  return (
    <div className="home-container">
      <h1 className="home-title">🛍 Available Products</h1>

      <div className="products-grid">
        {products.length > 0 ? (
          products.map((p) => (
            <div className="product-card" key={p.id}>
              <img
                src={`http://127.0.0.1:8000${p.product_image}`}
                alt={p.product_name}
                className="product-image"
              />

              <h3>{p.product_name}</h3>
              <p className="price">₹{p.product_price}</p>
              <p className="stock">Stock: {p.product_stock}</p>

              <button onClick={() => addToCart(p.id)}>
                Add to Cart
              </button>
            </div>
          ))
        ) : (
          <p>No products available</p>
        )}
      </div>
    </div>
  );
}

export default Home;