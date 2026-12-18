@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist ".venv\Scripts\activate.bat" (
    echo [错误] 找不到 .venv，请先创建虚拟环境。
    pause
    exit /b 1
)
call ".venv\Scripts\activate.bat"
title ai-app-dev - Python 3.12
echo ============================================
echo  已进入 ai-app-dev，虚拟环境已激活
echo  python -V                                      查看版本
echo  uvicorn app.main:app --reload --port 8000     启动服务
echo  exit                                          退出
echo ============================================
echo.
cmd /k