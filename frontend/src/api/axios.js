// src/api/axios.js
import axios from "axios";

const api = axios.create({
    baseURL: "http://127.0.0.1:8000/api/", // 后端地址
    timeout: 5000,
});

// 请求拦截器：自动附加 Token（如果你后续加了 JWT）
api.interceptors.request.use(
    (config) => {
        const token = localStorage.getItem("token");
        if (token) {
            config.headers.Authorization = `Bearer ${token}`;
        }
        return config;
    },
    (error) => Promise.reject(error)
);

export default api;
