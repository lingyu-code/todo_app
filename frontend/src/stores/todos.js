import { defineStore } from "pinia";
import { getTodos, createTodo, updateTodo, deleteTodo } from "../api/todos";

export const useTodoStore = defineStore("todos", {
    state: () => ({
        todos: [],
    }),
    actions: {
        async fetchTodos() {
            const res = await getTodos();
            this.todos = res.data;
        },
        async addTodo(data) {
            const res = await createTodo(data);
            this.todos.push(res.data);
        },
        async editTodo(id, data) {
            const res = await updateTodo(id, data);
            const index = this.todos.findIndex((t) => t.id === id);
            if (index !== -1) this.todos[index] = res.data;
        },
        async removeTodo(id) {
            await deleteTodo(id);
            this.todos = this.todos.filter((t) => t.id !== id);
        },
    },
});
