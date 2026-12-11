
import axios from "axios";

const API = axios.create({
  baseURL: import.meta.env.PROD
    ? "https://job-sheild-ai-yd92.onrender.com"
    : "http://127.0.0.1:8000",
});

API.interceptors.request.use(
  (config) => {
    const token =
      localStorage.getItem("token") ||
      sessionStorage.getItem("token");

    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    return config;
  },
  (error) => Promise.reject(error)
);

export default API;
