# TextBoost 文本速贴 ⚡

> 把常用文本绑定到快捷键，一键粘贴到任意应用——客服话术、邮箱签名、常用地址、代码片段，再也不用反复打字。

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Windows](https://img.shields.io/badge/Windows-10%2F11-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)
![Deps](https://img.shields.io/badge/依赖-零第三方-brightgreen)

---

## 它解决什么问题

你是否经常要反复输入同样的内容：邮箱、收货地址、公司介绍、客服话术、代码片段……每次都要翻出来复制，或者重新打一遍，又慢又烦。

**TextBoost 让你把这些常用文本绑定到快捷键**。在任何应用里（微信、Word、浏览器、IDE……），按一下对应快捷键，这段文字就自动粘贴进去。

## 核心价值

- **高频刚需**：对需要反复输入相同文本的人（客服、运营、程序员、写作者），是每天数十次的操作
- **安装即用**：配置一次槽位文本，之后按快捷键即可，零学习成本
- **零配置差异化**：AutoHotkey 也能做但要写脚本；TextBoost 图形化配置、即装即用
- **极轻量**：零第三方依赖，纯 Python 标准库 + Win32 API，不用全局键盘钩子（避免误报）

## 功能优先级

| 优先级 | 功能 | 状态 |
| --- | --- | --- |
| P0 | 9 个速贴槽位，快捷键一键粘贴 | ✅ v1.0 |
| P0 | 图形化配置面板（编辑槽位文本） | ✅ v1.0 |
| P1 | 自定义修饰键（Ctrl+Alt / Ctrl+Shift 等） | ✅ v1.0 |
| P1 | 配置持久化、启动自动加载 | ✅ v1.0 |
| P2 | 搜索式速贴面板、无限槽位、导入导出 | 规划中 |

## 快速开始

要求：**Windows 10/11 + Python 3.8+（64 位）**，无需任何第三方库。

1. **配置槽位**：双击 `config.bat`（或 `python main.py --config`），给槽位填上常用文本，点保存。
2. **启动守护**：双击 `run.bat`（或 `python main.py`），常驻后台。
3. **使用**：在任意应用里按对应快捷键即可粘贴。

## 默认快捷键

修饰键默认 `Ctrl + Alt`（可在配置面板修改）：

| 快捷键 | 粘贴内容 |
| --- | --- |
| `Ctrl + Alt + 1` | 槽位 1 的文本 |
| `Ctrl + Alt + 2` | 槽位 2 的文本 |
| … | … |
| `Ctrl + Alt + 9` | 槽位 9 的文本 |

> 提示：速贴通过「写入剪贴板 + 模拟 Ctrl+V」实现，会**覆盖你当前的剪贴板内容**，这是此类工具的通用做法。

## 真实使用场景

见 [examples/usage.md](examples/usage.md)。

## 运行测试

```bash
python -m unittest discover -s tests -t . -v
```

## 目录结构

```
TextBoost/
├── main.py            # 入口（守护进程 / 配置）
├── config_ui.py       # 配置面板（tkinter）
├── textboost/
│   ├── snippets.py    # 槽位管理 + 配置持久化 + 快捷键映射（纯逻辑）
│   ├── win32api.py    # Win32 后端（热键 / 剪贴板 / 模拟粘贴）
│   └── daemon.py      # 热键守护逻辑
├── tests/             # 单元测试
├── examples/usage.md  # 真实场景示例
├── README.md
├── CHANGELOG.md
└── LICENSE
```

## 已知限制

- 仅支持 Windows（依赖 Win32 API）。
- 快捷键为固定槽位制，暂不支持搜索式面板（规划中）。
- 个别程序对模拟按键粘贴的兼容性不同（如部分终端）。

## 增长验证指标

| 指标 | 定义 | 目标（发布后 30 天） |
| --- | --- | --- |
| 下载量 | Releases 下载 + clone 数 | ≥ 100 |
| 激活率 | 下载后成功配置并触发一次速贴的用户占比 | ≥ 40% |
| 留存 | 7 日 / 30 日仍活跃用户占比 | 7 日 ≥ 30% |
| 关键功能使用次数 | 速贴触发次数 | 人均 ≥ 10 次/周 |
| 星标增长 | GitHub Star 数 | ≥ 20 |

## License

[MIT](./LICENSE) © 2026
