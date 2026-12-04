# DECISIONS.md — 技术决策记录

## 2026-12-04

1. **包名采用 `things_lite`**（原 `newthings`）
   - 原因：与产品名 Things Lite 一致、符合 Python 包命名规范；`newthings` 是 `uv init` 的占位名
   - 影响：导入路径变为 `things_lite.*`；GitHub 仓库名 `NewLite` 保持不变（用户决定）

2. **平台定为 macOS + Windows**
   - 原因：用户要求双平台
   - 影响：代码避免 macOS 专有 API，路径用 `pathlib`/`QStandardPaths`；PyInstaller 分平台打包（不支持交叉编译）

3. **Python 3.12**
   - 原因：项目 `.python-version`=3.12、`requires-python>=3.12`，勿擅自升级

4. **依赖版本策略：`>=` 宽松下限 + uv.lock 锁定**
   - 原因：`pyproject.toml` 声明兼容范围，`uv.lock` 锁定精确版本保证可复现

5. **视图不复制任务数据，统一 SchedulingService 筛选**
   - 原因：避免各视图出现数据不一致（详见 ARCHITECTURE.md）
