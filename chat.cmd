@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist ".venv\Scripts\activate.bat" (
    echo [错误] 找不到 .venv，请先创建虚拟环境。
    pause
    exit /b 1
)
call ".venv\Scripts\activate.bat"
title ai-app-dev - 命令行聊天
python scripts\chat_cli.py
echo.
pause