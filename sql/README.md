# 充电站营收 mock 数据导入说明

## 文件清单

| 文件 | 表 | 数据量 | 依赖 |
|------|----|----|----|
| `charge_station_mock_data.sql` | `"charge station"` | 32 | 无（先导入） |
| `charge_revenue_mock_data.sql` | `charge_revenue` | 32 | `"charge station"` |

## 数据来源

前端项目 `D:\能源岗管理项目平台\my-vue-admin\src\mock\index.ts` 中：

- `chargingStation` (第 239-624 行) → `"charge station"` 表
- `chargingStation2` (第 700-1117 行) → `charge_revenue` 表

数据完全一致地复刻了 mock 32 个站点的所有字段。

## 使用方法

### 方式一：分两次执行（推荐，可定位问题）

```bash
psql -U <user> -d <dbname> -f charge_station_mock_data.sql
psql -U <user> -d <dbname> -f charge_revenue_mock_data.sql
```

### 方式二：在 psql 交互式命令行中

```sql
\i sql/charge_station_mock_data.sql
\i sql/charge_revenue_mock_data.sql
```

### 方式三：DBeaver / Navicat 等 GUI

依次打开并执行两个 .sql 文件。

## 表结构参考

- `src/ChargeStation/model.py` → `ChargeStation` (表名 `"charge station"`)
- `src/ChargeRevenue/model.py` → `ChargeRevenue` (表名 `charge_revenue`)

## 重要注意事项

### 1. 表名带空格

`"charge station"` 中间有空格，PostgreSQL 必须在所有引用处使用**双引号**包裹：

```sql
SELECT * FROM "charge station";           -- ✓
SELECT * FROM charge station;             -- ✗ 语法错误
```

### 2. 字段名 typo（来自 SQLModel 定义）

- `stateion` (charge_revenue) — 疑似 `statistic` 笔误，未改动
- `member_amout` (charge_revenue) — 疑似 `member_amount` 笔误，未改动

导入脚本中严格沿用上述拼写。如果将来后端修复了 typo，需要同步更新本文件。

### 3. 百分比的负值

`day_percent` / `month_percent` 在 mock 中含负值（如 `-5.30`）。SQLModel 的 `ge=0, le=100` 仅在 **Pydantic 应用层**校验，**数据库层并未生成 CHECK 约束**，所以负值可正常入库。

如需在数据库层也加约束，可执行：

```sql
ALTER TABLE charge_revenue
  ADD CONSTRAINT ck_day_percent   CHECK (day_percent   BETWEEN -100 AND 100),
  ADD CONSTRAINT ck_month_percent CHECK (month_percent BETWEEN -100 AND 100);
```

### 4. 字段对应关系

```text
前端 mock            charge_revenue          说明
─────────          ──────────────          ────
id                 station_id              FK
name / city        (JOIN 取自 station)     不入表
count              (JOIN 取自 station)     = fast_count + slow_count
electricity        electricity_amount
parkingFee         parking_fee_amount
serviceFee         service_fee_amount
member             member_amout            [typo]
month              month_amount            INTEGER
percent            day_percent             可负
mpercent           month_percent           可负
—                  stateion                NULL（mock 无对应字段）
—                  created_at / updated_at 固定 '2026-06-13 12:00:00'
```

### 5. 时间戳统一

mock 数据无时间字段，所有 `created_at` / `updated_at` 统一填充为 `'2026-06-13 12:00:00'`，方便数据快照管理。

## 验证

每个 SQL 文件末尾都附带了验证脚本（已注释）。导入完成后可取消注释并执行：

```sql
-- 数据行数
SELECT COUNT(*) FROM charge_revenue;            -- 预期 32
SELECT COUNT(*) FROM "charge station";          -- 预期 32

-- 金额合计
SELECT
  SUM(electricity_amount), SUM(parking_fee_amount),
  SUM(service_fee_amount), SUM(member_amout), SUM(month_amount)
FROM charge_revenue;

-- 外键完整性
SELECT cr.station_id
FROM charge_revenue cr
LEFT JOIN "charge station" cs ON cs.station_id = cr.station_id
WHERE cs.station_id IS NULL;
-- 预期：0 行

-- JOIN 验证（模拟前端 getRevenueList 返回结构）
SELECT
  cr.id, cs.station_id, cs.name, cs.city,
  (cs.fast_count + cs.slow_count) AS count,
  cr.electricity_amount, cr.parking_fee_amount, cr.service_fee_amount,
  cr.month_amount, cr.member_amout,
  cr.day_percent, cr.month_percent
FROM charge_revenue cr
JOIN "charge station" cs ON cs.station_id = cr.station_id
ORDER BY cr.id;
```

## 重新导入 / 重置

如需清空再导入：

```sql
TRUNCATE TABLE charge_revenue RESTART IDENTITY;
TRUNCATE TABLE "charge station" RESTART IDENTITY CASCADE;
-- 然后重新执行两个 .sql 文件
```

> `CASCADE` 用于处理外键依赖（charge_revenue → charge station）。
