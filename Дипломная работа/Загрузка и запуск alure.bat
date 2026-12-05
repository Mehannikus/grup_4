@echo off
chcp 65001 >nul
title Allure из Яндекс.Диска
color 0A

echo ============================================================
echo  Загрузка и запуск Allure отчёта
echo ============================================================
echo.

set "ZIP=%USERPROFILE%\Desktop\allure-report.zip"
set "DIR=%USERPROFILE%\Desktop\allure-report"
set "URL=https://disk.yandex.ru/d/UhpwTOyn-w6BOg"

echo [1/3] Получаю ссылку...
powershell -NoProfile -Command "(Invoke-RestMethod 'https://cloud-api.yandex.net/v1/disk/public/resources/download?public_key=%URL%').href" > "%TEMP%\aurl.txt" 2>nul
if not exist "%TEMP%\aurl.txt" (
    echo ОШИБКА: не удалось получить ссылку
    pause
    exit /b 1
)
set /p DURL=<"%TEMP%\aurl.txt"
del "%TEMP%\aurl.txt"

echo [2/3] Скачиваю...
powershell -NoProfile -Command "Invoke-WebRequest '%DURL%' -OutFile '%ZIP%'"

echo [3/3] Распаковываю и запускаю...
if exist "%DIR%" rmdir /s /q "%DIR%"
powershell -NoProfile -Command "Expand-Archive '%ZIP%' '%DIR%' -Force"
del "%ZIP%"

echo.
echo ============================================================
echo  Запуск отчёта в браузере...
echo ============================================================

:: Проверяем, установлен ли Python
python --version >nul 2>&1
if %ERRORLEVEL% EQU 0 (
    echo Запускаю через Python HTTP-сервер...
    cd /d "%DIR%"
    start "" http://localhost:8000
    python -m http.server 8000
) else (
    echo Python не найден. Открываю папку...
    echo Установите Python или Allure CLI для автозапуска.
    explorer "%DIR%"
    pause
)