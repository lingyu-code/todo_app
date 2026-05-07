<template>
    <div class="login-container">
        <h2>登录</h2>
        <form @submit.prevent="handleLogin">
            <div>
                <label>用户名</label>
                <input v-model="username" type="text" required />
            </div>
            <div>
                <label>密码</label>
                <input v-model="password" type="password" required />
            </div>
            <button type="submit">登录</button>
        </form>
        <p>
            还没有账号？
            <router-link to="/register">去注册</router-link>
        </p>
    </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useUserStore } from "../stores/user";

const router = useRouter();
const userStore = useUserStore();

const username = ref("");
const password = ref("");

const handleLogin = async () => {
    try {
        const payload = { username: username.value, password: password.value };
        console.log("[Login] Payload:", payload);
        console.log("[Login] Token in localStorage:", localStorage.getItem("token"));
        console.log("[Login] Axios baseURL:", (await import("../api/axios")).default.defaults.baseURL);
        await userStore.loginUser({ username: username.value, password: password.value });
        console.log("[Login] Login successful, redirecting...");
        router.push("/todos");
    } catch (error) {
        if (error.response) {
            // 后端返回了错误响应
            console.error("[Login] Server error status:", error.response.status);
            console.error("[Login] Server error data:", error.response.data);
            alert("登录失败：" + (error.response.data?.error || JSON.stringify(error.response.data)));
        } else if (error.request) {
            // 请求已发出但没有收到响应
            console.error("[Login] No response received - network error or CORS issue");
            console.error("[Login] Error request:", error.request);
            alert("登录失败：无法连接到服务器，请检查后端是否运行在 http://127.0.0.1:8000");
        } else {
            // 其他错误
            console.error("[Login] Error:", error.message);
            alert("登录失败：" + error.message);
        }
    }
};
</script>
