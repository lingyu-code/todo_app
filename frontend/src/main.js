import { createApp } from "vue";
import { createPinia } from "pinia";
import App from "./App.vue";
import router from "./router";

// 创建 Vue 应用
const app = createApp(App);

// 挂载 Pinia（状态管理）
app.use(createPinia());

// 挂载 Router（路由）
app.use(router);

// 挂载到 DOM
app.mount("#app");
