# 更新日志（Changelog）

## [1.0.0] - 2026-12-25

### 新增
- 9 个速贴槽位，快捷键一键粘贴常用文本
- 图形化配置面板（编辑槽位文本、启用/禁用）
- 自定义修饰键（Ctrl+Alt / Ctrl+Shift / Alt+Shift / Ctrl+Alt+Shift）
- 配置持久化（`~/.textboost/config.json`），启动自动加载
- Win32 后端：全局热键、剪贴板写入、模拟 Ctrl+V 粘贴（ctypes，零依赖）
- 单元测试（snippets / daemon，覆盖核心逻辑与边界场景）

### 说明
- 首个稳定版本，零第三方依赖，仅 Windows 10/11 + Python 3.8+（64 位）。

### 路线图
- 搜索式速贴面板（关键词过滤）
- 无限槽位与分组
- 配置导入 / 导出
- 系统托盘图标
