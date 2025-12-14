@echo off
title Smart Streetlight Energy Analysis Platform

echo ============================================
echo  Smart Streetlight Energy Analysis Platform
echo  Starting servers...
echo ============================================
echo.

:: Start Backend (Flask) in a new window
echo [1/2] Starting Backend Server (Flask)...
start "Backend - Flask API" cmd /k "cd /d %~dp0backend && python app.py"

:: Wait a moment for backend to initialize
timeout /t 3 /nobreak > nul

:: Start Frontend (Vite) in a new window
echo [2/2] Starting Frontend Server (Vite)...
start "Frontend - Vite" cmd /k "cd /d %~dp0frontend && npm run dev"

:: Wait for frontend to start
timeout /t 5 /nobreak > nul

:: Open the browser
echo.
echo ============================================
echo  Opening browser at http://localhost:3000
echo ============================================
start http://localhost:3000

echo.
echo Both servers are running!
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo Close this window to keep servers running,
echo or close the individual server windows to stop them.
echo.
pause
