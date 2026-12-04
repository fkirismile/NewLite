# DEVELOPMENT_ROADMAP.md — 开发路线图

状态取值：NOT_STARTED / IN_PROGRESS / BLOCKED / COMPLETED。

## Phase 0：项目审查与基础设施 — IN_PROGRESS
- 目标：审查项目现状，建立长期文档体系，统一命名与依赖
- 任务：审查目录/配置/Python/uv/依赖/git、建立文档、确定架构与路线
- 验收：结构明确、环境明确、文档建立、路线明确、可启动

## Phase 1：项目基础设施 — NOT_STARTED
- 任务：PySide6 主窗口、SQLite 连接、SQLAlchemy 配置、Alembic 迁移、配置系统、日志系统、基础异常处理
- 验收：软件可启动，数据库可连接并保存数据

## Phase 2：任务管理核心 — NOT_STARTED
- 任务：Task 模型 / Repository / Service、创建/编辑/删除/完成/备注、持久化
- 验收：完整任务 CRUD，重启后数据不丢失

## Phase 3：核心任务视图 — NOT_STARTED
- 任务：Inbox / Today / Upcoming / Anytime / Someday / Logbook + SchedulingService
- 验收：任务在各视图正确显示与更新

## Phase 4：项目与组织管理 — NOT_STARTED
- 任务：Projects / Areas / Tags / Checklists / 项目进度
- 验收：能通过项目与领域组织大量任务

## Phase 5：高级功能 — NOT_STARTED
- 任务：重复任务、日历视图、全局搜索、快捷键、系统通知、任务历史
- 验收：独立测试，不影响核心功能

## Phase 6：UI/UX 优化 — NOT_STARTED
- 任务：统一视觉规范、浅色/深色主题、拖拽、动态交互、快速添加、快捷操作、窗口状态保存

## Phase 7：测试、打包与发布 — NOT_STARTED
- 任务：完整自动化测试、数据备份/恢复、迁移测试、Bug 修复、macOS + Windows 打包、最终文档
- 最终交付：可长期独立运行的 Things Lite 桌面应用
