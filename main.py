#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
开发喵 Main Entry - AI 驱动的开发自动化系统
"""

import sys
from pathlib import Path

# 添加项目路径
sys.path.insert(0, str(Path(__file__).parent))

def main():
    """主函数"""
    print("🐱 开发喵启动...")
    print("📍 工作目录:", Path(__file__).parent)
    print("✅ 系统就绪")
    print("\n命令:")
    print("  python main.py --status    # 查看状态")
    print("  python main.py --run       # 运行任务")
    print("  python main.py --help      # 帮助信息")
    return 0

if __name__ == "__main__":
    sys.exit(main())
