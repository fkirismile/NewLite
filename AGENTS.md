# AGENTS.md — Things Lite 开发规则（长期有效）

## 项目目标
参考 Things 3 核心工作流的个人任务管理桌面软件，本地优先、不依赖云服务。
- 平台：macOS 与 Windows（代码双平台，打包分平台）
- 语言：Python 3.12+（以项目 `.python-version`=3.12 为准，勿擅自升级）
- 最终交付：可长期独立运行的桌面应用

## 技术栈
PySide6 / SQLite / SQLAlchemy / Alembic / Pydantic / Pytest / uv / PyInstaller
- 不无理由增加依赖；加依赖用 uv 管理并更新锁文件；版本策略见 DECISIONS.md

## 代码组织
- 业务逻辑、数据访问、UI 三者分离，不把所有代码写在一个文件
- 包结构（随阶段逐步落地）：`things_lite/app/`(UI)、`things_lite/services/`(业务)、
  `things_lite/repositories/`(数据访问)、`things_lite/models/`(ORM)、`things_lite/db/`(引擎/会话/迁移)、
  `things_lite/config/`、`things_lite/logging/`
- 入口：根目录 `main.py`

## 架构约束
- 禁止为实现简单功能大规模重构；确需重构先说明问题/必要性/影响，保留旧功能，更新 ARCHITECTURE.md
- 禁止破坏现有数据：数据库改动必须走 Alembic 迁移并考虑兼容与回滚
- 视图与数据分离：各视图是任务的筛选结果，不复制任务数据（统一 SchedulingService）

## 测试要求
- 关键业务逻辑必须有测试；每完成功能运行单测/集成测试/导入检查/启动检查
- 真实记录测试结果到 TEST_REPORT.md；禁止删测试、降标准或改预期来掩盖错误；无法运行记 BLOCKED

## Git 规范
- 稳定功能后建立提交，提交信息清晰
- 禁用 `git reset --hard` / `git clean -fd` / 强推；不擅自 `git push`
- 保留工作区用户未提交的修改

## 禁止事项
- 禁止虚构进度（不存在的功能/测试/文件）；实际代码与测试结果 > 文档
- 修改前先读相关代码与调用关系；每次只处理一个明确目标；不覆盖已有配置

## 工作流程（每次启动）
1. 读 AGENTS.md、CURRENT_STATE.md、DEVELOPMENT_ROADMAP.md、TASKS.md、最近 DEVELOPMENT_LOG.md
2. 对照实际代码核实文档是否过期
3. 检查 git status、依赖环境、测试结果
4. 确定当前唯一目标（不跳阶段）
5. 实现 → 验证 → 更新文档 → git 检查点
6. 输出工作报告

## 协作规则（用户指定）
- 做任何事之前先问用户；先展示要做什么、要写什么代码，经同意后再动手
- 用户会纠正错误或给出更好方法
- 依赖由用户自行安装，我只提供命令
