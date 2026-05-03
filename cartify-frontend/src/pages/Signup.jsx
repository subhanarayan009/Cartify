import { useState } from "react";
import { useNavigate } from "react-router-dom";
import API from "../services/api";

function Signup() {
  const navigate = useNavigate();
  const [form, setForm] = useState({
    user_name: "",
    email: "",
    password: "",
    location:"",
    pincode:"",
  });

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    API.post("signup/", form)
      .then(() => {
        alert("Signup successful");
        navigate("/login");
      })
      .catch(() => alert("Signup failed"));
  };

  return (
    <div>
      <h1>Signup</h1>

      <form onSubmit={handleSubmit}>
        <input
          name="user_name"
          placeholder="Username"
          onChange={handleChange}
        />

        <input
          name="email"
          placeholder="Email"
          onChange={handleChange}
        />

        <input
          name="password"
          type="password"
          placeholder="Password"
          onChange={handleChange}
        />

         <input
          name="location"
          type="text"
          placeholder="Location"
          onChange={handleChange}
        />

         <input
          name="pincode"
          type="number"
          placeholder="Pincode"
          onChange={handleChange}
        />

        <button type="submit">Signup</button>
      </form>
    </div>
  );
}

export default Signup;