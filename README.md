# Todo App — 待办事项管理应用

一个基于 **Django REST Framework + Vue 3** 的全栈待办事项管理应用，支持用户注册、登录和个人的任务 CRUD 操作。

## 技术栈

| 层      | 技术                                                      |
|---------|----------------------------------------------------------|
| 前端    | Vue 3 (Composition API) + Vite + Pinia + Vue Router + Axios |
| 后端    | Django 5.2 + Django REST Framework                        |
| 数据库  | MySQL 8.0                                                 |
| 认证    | 自定义 Token 认证 (SHA-256)                                |

## 功能

- ✅ **用户注册** — 新用户注册，密码自动哈希加密
- ✅ **用户登录** — 验证后返回 Token，用于后续请求
- ✅ **查看我的任务** — 每个用户只能看到自己的任务（数据隔离）
- ✅ **创建任务** — 添加新的待办事项
- ✅ **更新任务** — 修改任务标题、描述、完成状态
- ✅ **删除任务** — 删除指定任务
- ✅ **路由守卫** — 未登录自动跳转到登录页

---

## 快速开始

### 环境要求

- Python >= 3.10
- Node.js >= 20
- MySQL 8.0

### 1. 克隆项目

```bash
git clone <项目地址>
cd todo_app
```

### 2. 后端设置

```bash
# 进入后端目录
cd backend

# 创建虚拟环境
python -m venv venv

# Windows 激活虚拟环境
venv\Scripts\activate

# 安装依赖
pip install -r requirements.txt

# 配置数据库（确保 MySQL 已运行）
# 修改 backend/backend/settings.py 中的数据库配置

# 创建数据库
mysql -u root -p -e "CREATE DATABASE todo_db CHARACTER SET utf8mb4;"

# 执行数据库迁移
python manage.py migrate

# 创建管理员（可选）
python manage.py createsuperuser

# 启动后端服务（默认 http://127.0.0.1:8000）
python manage.py runserver 8000
```

### 3. 前端设置

```bash
# 打开新终端，进入前端目录
cd frontend

# 安装依赖
npm install

# 启动开发服务器（默认 http://localhost:5173）
npm run dev
```

### 4. 访问应用

打开浏览器访问 **http://localhost:5173**

---

## API 文档

### 用户模块 (`/api/users/`)

**注册**
```bash
curl -X POST http://127.0.0.1:8000/api/users/register/ \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@test.com","password":"123456"}'
```
响应：`{"message": "注册成功", "id": 1}`

**登录**
```bash
curl -X POST http://127.0.0.1:8000/api/users/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"test","password":"123456"}'
```
响应：`{"user": {"id": 1, "username": "test", "email": "test@test.com"}, "token": "abc123..."}`

### 待办事项模块 (`/api/todos/`)

所有请求需在 Header 中添加 `Authorization: Bearer <token>`

**获取我的任务列表**
```bash
curl http://127.0.0.1:8000/api/todos/ \
  -H "Authorization: Bearer <your-token>"
```

**创建任务**
```bash
curl -X POST http://127.0.0.1:8000/api/todos/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your-token>" \
  -d '{"title":"买牛奶","description":"记得买低脂的"}'
```

**更新任务**
```bash
curl -X PUT http://127.0.0.1:8000/api/todos/1/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <your-token>" \
  -d '{"title":"买牛奶","status":true}'
```

**删除任务**
```bash
curl -X DELETE http://127.0.0.1:8000/api/todos/1/ \
  -H "Authorization: Bearer <your-token>"
```

---

## 项目结构

详见 [docs/project_struct.md](docs/project_struct.md)

```
todo_app/
├── backend/          # Django 后端（users + todos 模块）
├── frontend/         # Vue 3 前端（axios + pinia + router）
├── docs/             # 项目文档
└── README.md
```

## 数据库

| 表     | 说明     | 外键                     |
|--------|---------|--------------------------|
| users  | 用户表   | —                        |
| todos  | 任务表   | user_id -> users.id      |
| authtoken_token | Token 表（仅限后台管理） | user_id -> users.id |

## 认证流程

1. **注册** → 密码经 `make_password()` 哈希后存入 DB，同时生成并保存 Token
2. **登录** → 后端用 `check_password()` 验证密码，返回 `{user, token}`
3. **请求** → 前端 Axios 拦截器自动在每个请求的 Header 中加入 `Authorization: Bearer <token>`
4. **验证** → 自定义 `UserTokenAuthentication` 从 Header 解析 Token，查询 User
5. **隔离** → `TodoViewSet.get_queryset()` 过滤 `user=self.request.user`，仅返回当前用户的待办

## 关键词

- 全栈待办应用
- Django REST Framework 教程
- Vue 3 实战项目
- Token 认证实现
- 前后端分离项目
- Python + Vue.js