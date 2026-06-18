# API 路径 RESTful 迁移对照表

> 迁移日期：2026-06-16  
> 原则：URL 用名词表示资源，HTTP Method 表示动作；查询类接口统一改为 GET + Query 参数。

## 用户 `/users`

| 旧路径 | 新路径 | Method | 说明 |
|--------|--------|--------|------|
| `POST /users/create` | `POST /users` | POST | 创建用户（公开，无需 Token） |
| `POST /users/login` | `POST /users/login` | POST | 登录（不变，认证类例外） |
| `GET /users/all` | `GET /users` | GET | 用户列表，Query: `page`, `pageSize`, `name`, `department` |
| `DELETE /users/delete?username=` | `DELETE /users/{id}` | DELETE | 按用户 ID 删除 |
| `GET /users/me` | `GET /users/me` | GET | 当前用户（不变） |
| `PATCH /users/{id}` | `PATCH /users/{id}` | PATCH | 更新用户（不变） |

## 充电站 `/charge/stations`

| 旧路径 | 新路径 | Method | 说明 |
|--------|--------|--------|------|
| `POST /charge/stations/create` | `POST /charge/stations` | POST | 创建充电站 |
| `GET /charge/stations/all` | `GET /charge/stations` | GET | 列表，Query: `name`, `station_id`, `status` |
| `GET /charge/stations/radios` | `GET /charge/stations/radios` | GET | 下拉选项（不变） |
| `PATCH /charge/stations/{id}` | `PATCH /charge/stations/{id}` | PATCH | 更新（不变） |
| `DELETE /charge/stations/{id}` | `DELETE /charge/stations/{id}` | DELETE | 删除（不变） |

## 充电桩 `/charge/piles`

| 旧路径 | 新路径 | Method | 说明 |
|--------|--------|--------|------|
| `POST /charge/piles/all` | `GET /charge/piles` | GET | 列表，Query: `station_id`, `status` |

## 充电订单 `/charge/orders`

| 旧路径 | 新路径 | Method | 说明 |
|--------|--------|--------|------|
| `POST /charge/orders/list` | `GET /charge/orders` | GET | 列表，Query: `order_id`, `status`, `pile_code`, `name`, `start_time`, `end_time` |
| `GET /charge/orders/{id}` | `GET /charge/orders/{id}` | GET | 详情（不变） |

## 营收 `/charge/revenue`

| 旧路径 | 新路径 | Method | 说明 |
|--------|--------|--------|------|
| `POST /charge/revenue/list` | `GET /charge/revenue` | GET | 列表，Query: `name` |

## 会员卡 `/member/cards`

| 旧路径 | 新路径 | Method | 说明 |
|--------|--------|--------|------|
| `POST /member/cards/list` | `GET /member/cards` | GET | 列表，Query: `page`, `pageSize`, `card_number`, `holder_name`, `holder_phone` |

## 中间件公开路径

| 旧 | 新 |
|----|-----|
| `/users/create` | `POST /users` |
| `/users/login` | `/users/login`（不变） |

## 前端同步文件

- `my-vue-admin/src/api/fastapi.ts` — 已全部更新为新路径

## Breaking Changes 注意

1. **删除用户**：从 `DELETE /users/delete?username=xxx` 改为 `DELETE /users/{id}`，参数从 username 改为 id。
2. **所有原 POST 查询接口**：请求体改为 URL Query 参数，Method 改为 GET。
