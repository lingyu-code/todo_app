<template>
    <div class="register-container">
        <h2>注册</h2>
        <form @submit.prevent="handleRegister">
            <div>
                <label>用户名</label>
                <input v-model="username" type="text" required />
            </div>
            <div>
                <label>邮箱</label>
                <input v-model="email" type="email" required />
            </div>
            <div>
                <label>密码</label>
                <input v-model="password" type="password" required />
            </div>
            <button type="submit">注册</button>
        </form>
        <p>
            已有账号？
            <router-link to="/login">去登录</router-link>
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
const email = ref("");
const password = ref("");

const handleRegister = async () => {
    try {
        const payload = { username: username.value, email: email.value, password: password.value };
        console.log("[Register] Payload:", payload);
        console.log("[Register] Token in localStorage:", localStorage.getItem("token"));
        const res = await userStore.registerUser({
            username: username.value,
            email: email.value,
            password: password.value,
        });
        console.log("[Register] Response:", res);
        alert("注册成功，请登录");
        router.push("/login");
    } catch (error) {
        console.error("[Register] Error:", error);
        console.error("[Register] Error response:", error.response?.data);
        console.error("[Register] Error status:", error.response?.status);
        alert("注册失败，请检查输入");
    }
};
</script>
