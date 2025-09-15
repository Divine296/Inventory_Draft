import React, { useState } from "react";
import { toast } from "sonner";
import api from "@/api"; // Axios instance
import LoginForm from "./LoginForm"; // your LoginForm component
import { useNavigate } from "react-router-dom";

const Login = () => {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [pending, setPending] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async () => {
    setPending(true);
    setError("");

    try {
      const response = await api.post("auth/login/", {
        username: email,
        password: password,
      });

      // Save token in localStorage
      localStorage.setItem("authToken", response.data.token);

      // Update Axios headers for future requests
      api.defaults.headers.common["Authorization"] = `Bearer ${response.data.token}`;

      toast.success("Login successful!");
      navigate("/dashboard"); // or your home route
    } catch (err) {
      console.error(err);
      if (err.response?.status === 401) {
        setError("Invalid username or password");
      } else {
        setError("Login failed. Please try again.");
      }
    } finally {
      setPending(false);
    }
  };

  return (
    <div className="max-w-sm mx-auto mt-20">
      <LoginForm
        email={email}
        password={password}
        pending={pending}
        error={error}
        onEmailChange={setEmail}
        onPasswordChange={setPassword}
        onSubmit={handleSubmit}
      />
    </div>
  );
};

export default Login;
