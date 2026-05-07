import { defineStore } from "pinia";
import { login, register } from "../api/users";

export const useUserStore = defineStore("user", {
    state: () => ({
        user: null,
        token: localStorage.getItem("token") || null,
    }),
    actions: {
        async loginUser(credentials) {
            const res = await login(credentials);
            // 后端返回 { user: {id, username, email}, token: "..." }
            this.user = res.data.user;
            this.token = res.data.token;
            localStorage.setItem("user", JSON.stringify(res.data.user));
            localStorage.setItem("token", res.data.token);
        },
        async registerUser(data) {
            const res = await register(data);
            return res; // 返回结果，方便前端判断是否成功
        },
        logout() {
            this.user = null;
            this.token = null;
            localStorage.removeItem("user");
            localStorage.removeItem("token");
        },
    },
});
