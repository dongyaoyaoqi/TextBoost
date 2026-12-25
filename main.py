# -*- coding: utf-8 -*-
"""TextBoost 入口。

  python main.py           启动热键守护进程
  python main.py --config  打开配置面板
"""
import sys

from textboost.snippets import SnippetStore
from textboost.daemon import run_daemon, CONFIG_PATH


def main():
    if "--config" in sys.argv or "--edit" in sys.argv:
        from config_ui import run_config_ui
        run_config_ui(CONFIG_PATH)
    else:
        store = SnippetStore(CONFIG_PATH)
        run_daemon(store)


if __name__ == "__main__":
    main()
