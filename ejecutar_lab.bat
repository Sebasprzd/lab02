@echo off
REM ========================================
REM Script de Ayuda para Lab02
REM ========================================

echo.
echo ========================================
echo  LAB02 - BASES DE DATOS NOSQL
echo ========================================
echo.

echo [INFO] Este script te ayudara a ejecutar el laboratorio paso a paso
echo.

REM Verificar Docker
echo [1/7] Verificando Docker...
docker compose ps >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker no esta corriendo o docker compose no funciona
    echo [SOLUCION] Inicia Docker Desktop y espera a que este listo
    pause
    exit /b 1
)
echo [OK] Docker esta corriendo
echo.

REM Verificar conda
echo [2/7] Verificando Conda...
conda --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Conda no esta disponible en este terminal
    echo.
    echo [SOLUCION]
    echo   1. Abre "Anaconda PowerShell Prompt" desde el menu de Windows
    echo   2. Navega a esta carpeta: cd %CD%
    echo   3. Ejecuta: conda activate lab02
    echo   4. Luego ejecuta los comandos manualmente (ver GUIA_EJECUCION.md)
    echo.
    pause
    exit /b 1
)
echo [OK] Conda esta disponible
echo.

REM Verificar si el entorno existe
echo [3/7] Verificando entorno lab02...
conda env list | findstr /C:"lab02" >nul 2>&1
if %errorlevel% neq 0 (
    echo [INFO] El entorno lab02 no existe. Creandolo...
    conda create -n lab02 python=3.10 -y
    if %errorlevel% neq 0 (
        echo [ERROR] No se pudo crear el entorno
        pause
        exit /b 1
    )
    echo [OK] Entorno creado
) else (
    echo [OK] Entorno lab02 existe
)
echo.

REM Activar entorno (nota: esto no funciona bien en batch, se requiere manual)
echo [4/7] ATENCION: Debes activar el entorno manualmente
echo.
echo Ejecuta el siguiente comando en este terminal:
echo.
echo    conda activate lab02
echo.
echo Luego ejecuta:
echo    pip install -r requirements.txt
echo    python test_connections.py
echo    python load_mongo_kz.py
echo    python load_redis_kz.py
echo    python load_hbase_kz.py
echo    jupyter lab
echo.

pause
