# DATABASE_DESIGN.md — 数据库设计

## 引擎与工具
SQLite（本地单文件）+ SQLAlchemy ORM + Alembic 迁移。

## 计划表结构（Phase 2+ 落地，当前为设计草案）

### tasks 任务
- id, title, notes, status（inbox/today/upcoming/anytime/someday/completed 等）, priority
- start_date, due_date, sort_order
- project_id (FK), area_id (FK)
- created_at, updated_at, completed_at

### projects 项目
- id, name, notes, due_date, status, sort_order, created_at, updated_at

### areas 领域
- id, name, sort_order

### tags 标签
- id, name

### task_tags 任务-标签（多对多）
- task_id (FK), tag_id (FK)

### checklist_items 子任务清单
- id, task_id (FK), title, is_done, sort_order

## 约束
- 任何结构变更必须通过 Alembic 迁移，禁止直接删库或重置用户数据
- 迁移前评估数据兼容性与回滚策略

## 当前状态
Phase 0：尚未建表。上表为设计草案，实现时以本文件为基线，变更同步更新。
