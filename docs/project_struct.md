# 项目结构

```
todo_app/
├── backend/                         # Django 后端
│   ├── manage.py                    # Django 管理命令入口
│   ├── backend/                     # Django 项目配置
│   │   ├── __init__.py
│   │   ├── settings.py              # 数据库、REST Framework 配置
│   │   ├── urls.py                  # 根路由（/api/users/, /api/todos/, /admin/）
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── users/                       # 用户模块
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py                # User 模型（id, username, password, email, token）
│   │   ├── authentication.py        # 自定义 Token 认证类 UserTokenAuthentication
│   │   ├── serializers.py           # UserSerializer, UserRegisterSerializer
│   │   ├── views.py                 # RegisterView, LoginView
│   │   ├── urls.py                  # /register/, /login/
│   │   ├── tests.py
│   │   └── migrations/
│   ├── todos/                       # 待办事项模块
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py                # Todo 模型（id, user FK, title, description, deadline, status）
│   │   ├── serializers.py           # TodoSerializer
│   │   ├── views.py                 # TodoViewSet (CRUD, 按用户隔离)
│   │   ├── urls.py                  # /todos/ (RESTful routes)
│   │   ├── tests.py
│   │   └── migrations/
│   └── requirements.txt
│
├── frontend/                        # Vue 3 前端
│   ├── index.html                   # HTML 入口
│   ├── vite.config.js               # Vite 构建配置
│   ├── package.json                 # 前端依赖
│   ├── jsconfig.json
│   ├── public/                      # 静态资源
│   └── src/
│       ├── main.js                  # Vue 应用入口
│       ├── App.vue                  # 根组件（<router-view />）
│       ├── api/                     # API 请求封装
│       │   ├── axios.js             # Axios 实例（baseURL、Token 拦截器）
│       │   ├── users.js             # register(), login()
│       │   └── todos.js             # getTodos(), createTodo(), updateTodo(), deleteTodo()
│       ├── stores/                  # Pinia 状态管理
│       │   ├── user.js              # 用户状态（user, token, login/logout）
│       │   └── todos.js             # 待办状态（todos, fetch/add/edit/remove）
│       ├── router/
│       │   └── index.js             # 路由配置 + 导航守卫（需登录跳转）
│       └── components/
│           ├── Login.vue            # 登录页
│           ├── Register.vue         # 注册页
│           └── Todo.vue             # 任务列表页（CRUD 操作）
│
├── docs/
│   └── project_struct.md            # 项目结构文档（本文档）
│
└── README.md                        # 项目说明文档
```

---

# 数据库设计

## users 表

| 字段     | 类型          | 说明                    |
|----------|---------------|------------------------|
| id       | INT (PK)      | 用户 ID，自增主键       |
| username | VARCHAR(50)   | 用户名（唯一）          |
| password | VARCHAR(128)  | 密码（Django make_password 哈希加密） |
| email    | VARCHAR(100)  | 邮箱（唯一）            |
| token    | VARCHAR(255)  | 登录 Token（SHA-256 哈希） |

## todos 表

| 字段        | 类型          | 说明              |
|-------------|---------------|-------------------|
| id          | INT (PK)      | 任务 ID，自增主键 |
| user_id     | INT (FK)      | 所属用户（外键 -> users.id） |
| title       | VARCHAR(100)  | 任务标题          |
| description | TEXT          | 任务描述          |
| deadline    | DATETIME      | 截止日期（可为空）|
| status      | BOOLEAN       | 完成状态（默认 false） |

---

# API 接口

## 用户模块 (`/api/users/`)

| 方法 | 路径        | 说明      | 请求体                                     | 响应                                          |
|------|-------------|-----------|--------------------------------------------|-----------------------------------------------|
| POST | /register/  | 用户注册  | `{username, email, password}`              | `{message: "注册成功", id: 1}`                |
| POST | /login/     | 用户登录  | `{username, password}`                     | `{user: {id, username, email}, token: "..."}` |

## 待办事项模块 (`/api/todos/`)

所有接口需要在 Header 中携带 `Authorization: Bearer <token>`

| 方法   | 路径      | 说明       | 请求体                                             | 响应                     |
|--------|-----------|------------|-----------------------------------------------------|--------------------------|
| GET    | /todos/   | 获取我的任务 | -                                                   | `[{id, user, title, ...}]` |
| POST   | /todos/   | 创建任务     | `{title, description?, deadline?}`                  | `{id, user, title, ...}` |
| PUT    | /todos/:id| 更新任务     | `{title?, description?, deadline?, status?}`        | `{id, user, title, ...}` |
| DELETE | /todos/:id| 删除任务     | -                                                   | 204 No Content           |