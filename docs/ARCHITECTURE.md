# ARCHITECTURE.md — 系统架构

## 总体分层（计划，随代码逐步落地）
```
UI (PySide6)
   │ 调用
Service (业务逻辑)
   │ 调用
Repository (数据访问)
   │ 调用
Model / DB (SQLAlchemy ORM + SQLite)
```

## 模块职责（计划）
- `things_lite/app/` —— PySide6 界面：窗口、视图、组件
- `things_lite/services/` —— 业务逻辑（含 SchedulingService 统一筛选）
- `things_lite/repositories/` —— 数据访问层（CRUD）
- `things_lite/models/` —— SQLAlchemy ORM 模型
- `things_lite/db/` —— engine / session / Alembic 迁移
- `things_lite/config/` —— 配置系统
- `things_lite/logging/` —— 日志系统

## 数据流
UI 事件 → Service（校验 + 业务规则）→ Repository（CRUD）→ SQLAlchemy Session → SQLite 文件。

## 关键设计点
- 视图与数据分离：Inbox/Today/Upcoming/Anytime/Someday/Logbook 都是任务的**筛选结果**，不复制任务数据
- SchedulingService 统一实现各视图的筛选规则
- 数据存储位置用 `QStandardPaths`（双平台），不用硬编码路径

## 跨平台约束
- 代码层跨平台：用 `pathlib` / `QStandardPaths`，禁用 macOS 专有 API
- PyInstaller 不支持交叉编译：macOS 包在 Mac 上打，Windows 包需在 Windows 机器上打

## 架构调整历史
- 2026-12-04（Phase 0）：确立分层结构与模块划分（尚未开始业务代码）
