# DEVELOPMENT_LOG.md — 开发日志

## 2026-12-04 — Phase 0 项目审查与基础设施
- **目标**：审查项目现状，建立长期文档体系，统一命名与依赖
- **修改文件**：
  - `pyproject.toml`（重写：name=things-lite、补运行时依赖与 dev 组）
  - `main.py`（改为入口，打印版本号）
  - 新建 `things_lite/__init__.py`
  - 新建 `AGENTS.md` 与 `docs/` 下 10 个文档
- **实现**：统一包名 `things_lite`；声明 PySide6/SQLAlchemy/Alembic/Pydantic 与 dev 组 pytest
- **测试**：`.venv/bin/python main.py` 输出 `Things Lite v0.1.0`，入口启动通过
- **问题**：用户描述「已建 uv venv」，初次实测无 `.venv`；后用户自行 `uv venv`，现已存在
- **决策**：包名 things_lite、双平台、Python 3.12（见 DECISIONS.md）
