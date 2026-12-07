"""
Peko 桌宠入口
运行: python main.py
"""
import os
import sys
import traceback
from datetime import datetime

_LOG_PATH = os.path.join(os.path.expanduser("~"), "Peko_debug.log")


def _setup_debug_log() -> None:
    """把 stdout/stderr 与未捕获异常落到 ~/Peko_debug.log。

    mac 打包是 windowed 模式（console=False），崩了 traceback 和 print 会被系统
    吞掉，表现就是「双击没反应」。这里统一重定向到用户家目录的日志文件，出问题
    后测试者把 ~/Peko_debug.log 发回来即可定位，不再靠猜。
    """
    try:
        log = open(_LOG_PATH, "a", encoding="utf-8", buffering=1)
        log.write(
            f"\n===== {datetime.now():%Y-%m-%d %H:%M:%S} 启动 "
            f"(platform={sys.platform}, frozen={getattr(sys, 'frozen', False)}) =====\n"
        )
        log.write(f"sys._MEIPASS = {getattr(sys, '_MEIPASS', None)}\n")
        log.write(f"sys.executable = {sys.executable}\n")
        log.flush()
        sys.stdout = log
        sys.stderr = log

        def _excepthook(exc_type, exc_value, exc_tb):
            log.write("".join(traceback.format_exception(exc_type, exc_value, exc_tb)))
            log.flush()

        sys.excepthook = _excepthook
    except Exception:
        pass


def main():
    _setup_debug_log()
    print("[Peko] 启动开始")
    try:
        from peko.main import main as peko_main
        print("[Peko] import peko.main 成功")
    except Exception:
        print("[Peko] import peko.main 失败")
        traceback.print_exc()
        sys.exit(2)
    try:
        peko_main()
    except SystemExit as e:
        print(f"[Peko] 退出 code={e.code}")
        raise
    except Exception:
        print("[Peko] 顶层未捕获异常")
        traceback.print_exc()
        sys.exit(3)


if __name__ == "__main__":
    main()