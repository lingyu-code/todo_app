<template>
    <div class="todo-container">
        <h2>我的任务</h2>
        <form @submit.prevent="addTask">
            <input v-model="title" type="text" placeholder="任务标题" required />
            <input v-model="description" type="text" placeholder="任务描述" />
            <button type="submit">添加任务</button>
        </form>

        <ul>
            <li v-for="todo in todoStore.todos" :key="todo.id">
                <span :class="{ completed: todo.status }">{{ todo.title }} - {{ todo.description }}</span>
                <button @click="toggleStatus(todo)">完成/未完成</button>
                <button @click="deleteTask(todo.id)">删除</button>
            </li>
        </ul>
    </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useTodoStore } from "../stores/todos";

const todoStore = useTodoStore();

const title = ref("");
const description = ref("");

onMounted(() => {
    todoStore.fetchTodos();
});

const addTask = async () => {
    await todoStore.addTodo({ title: title.value, description: description.value });
    title.value = "";
    description.value = "";
};

const toggleStatus = async (todo) => {
    await todoStore.editTodo(todo.id, { ...todo, status: !todo.status });
};

const deleteTask = async (id) => {
    await todoStore.removeTodo(id);
};
</script>

<style scoped>
.todo-container {
    max-width: 600px;
    margin: auto;
    padding: 2rem;
}

.completed {
    text-decoration: line-through;
    color: gray;
}
</style>
