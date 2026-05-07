import { createRouter, createWebHistory } from "vue-router";
import LoginPage from "../components/Login.vue";
import RegisterPage from "../components/Register.vue";
import TodoPage from "../components/Todo.vue";

const routes = [
  { path: "/login", name: "Login", component: LoginPage },
  { path: "/register", name: "Register", component: RegisterPage },
  { path: "/todos", name: "Todos", component: TodoPage, meta: { requiresAuth: true } },
  { path: "/", redirect: "/login" },
];

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes,
});

router.beforeEach((to, from, next) => {
  const user = localStorage.getItem("user");
  if (to.meta.requiresAuth && !user) {
    next("/login");
  } else {
    next();
  }
});

export default router;
