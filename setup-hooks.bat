@echo off
REM Setup git hooks for this project
REM Run this after cloning the repository

echo Setting up git hooks...
echo.

REM Create directories in .git
if not exist .git\hooks mkdir .git\hooks
if not exist .git\hooks\scripts mkdir .git\hooks\scripts
if not exist .git\gates mkdir .git\gates

REM Copy hook entry points
echo Copying hook files...
copy /Y .githooks\pre-commit .git\hooks\pre-commit >nul
copy /Y .githooks\pre-commit.cmd .git\hooks\pre-commit.cmd >nul
copy /Y .githooks\pre-push .git\hooks\pre-push >nul
copy /Y .githooks\pre-push.cmd .git\hooks\pre-push.cmd >nul
copy /Y .githooks\commit-msg .git\hooks\commit-msg >nul
copy /Y .githooks\commit-msg.cmd .git\hooks\commit-msg.cmd >nul

REM Copy all gate scripts
echo Copying gate scripts...
copy /Y .githooks\scripts\*.mjs .git\hooks\scripts\ >nul

REM Copy gates config
echo Copying gates config...
copy /Y .gates\config.json .git\gates\config.json >nul

REM Copy gitleaks config if exists
if exist .gitleaks.toml (
    copy /Y .gitleaks.toml .git\gitleaks.toml >nul
)

REM Delete source folders after copying
echo Cleaning up source folders...
rmdir /S /Q .githooks >nul 2>&1
rmdir /S /Q .gates >nul 2>&1

echo.
echo ✅ Git hooks installed successfully!
echo.
echo Hooks are now active in .git/hooks/
echo Gate scripts are in .git/hooks/scripts/
echo Gate config is in .git/gates/config.json
echo.
echo Source folders (.githooks and .gates) have been removed from project root.
