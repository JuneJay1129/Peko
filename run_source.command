#!/bin/bash
# Peko 源码版一键启动（macOS）
cd "$(dirname "$0")"

# 清除隔离开标记（从微信/浏览器下载的文件会被 macOS 标记）
xattr -dr com.apple.quarantine . 2>/dev/null || true

# 检查 python3
if ! command -v python3 >/dev/null 2>&1; then
  echo "未检测到 python3，请先安装命令行工具："
  echo "  终端里运行：xcode-select --install"
  echo "  装好后重新双击本脚本"
  read -r -n1 -s -p "按任意键退出..." && echo
  exit 1
fi

# 首次创建虚拟环境
if [ ! -d ".venv" ]; then
  echo "首次运行，创建虚拟环境..."
  python3 -m venv .venv
fi
source .venv/bin/activate

# 安装依赖
echo "安装依赖（需联网，首次较慢）..."
python -m pip install --upgrade pip -q
python -m pip install -r requirements.txt

# 启动
echo "启动 Peko ..."
python main.py
code=$?
echo ""
echo "Peko 已退出（退出码 $code）"
if [ $code -ne 0 ]; then
  echo "上面若有 Traceback / ImportError / ModuleNotFoundError，请整段截图或复制发回，可直接定位问题。"
fi
read -r -n1 -s -p "按任意键关闭..." && echo
