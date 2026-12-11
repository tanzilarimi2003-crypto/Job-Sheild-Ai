import { createContext, useContext, useState } from "react";
import API from "../services/api";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [token, setToken] = useState(
    localStorage.getItem("token")
  );

  const [user, setUser] = useState(() => {
    const savedUser = localStorage.getItem("user");
    return savedUser ? JSON.parse(savedUser) : null;
  });

  async function login(email, password, remember) {
    const response = await API.post("/api/auth/login", {
      email,
      password,
    });

    const accessToken = response.data.access_token;

    if (remember) {
      localStorage.setItem("token", accessToken);
      sessionStorage.removeItem("token");
    } else {
      sessionStorage.setItem("token", accessToken);
      localStorage.removeItem("token");
    }

    setToken(accessToken);

    return response.data;
  }

  async function register(fullName, email, password) {
    const response = await API.post("/api/auth/register", {
      full_name: fullName,
      email,
      password,
    });

    return response.data;
  }

  function logout() {
    localStorage.removeItem("token");
    localStorage.removeItem("user");

    setToken(null);
    setUser(null);
  }

  const value = {
    token,
    user,
    setUser,
    login,
    register,
    logout,
    isAuthenticated: !!token,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  return useContext(AuthContext);
}