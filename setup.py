#!/usr/bin/env python3
"""
Unified Setup Script for django2
Handles git hooks installation and project initialization
Works on Windows, macOS, and Linux
"""

import os
import sys
import shutil
import subprocess
import platform
from pathlib import Path


def print_header(text):
    """Print a formatted header"""
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")


def run_command(cmd, cwd=None, check=True):
    """Run a shell command"""
    try:
        result = subprocess.run(
            cmd, shell=True, cwd=cwd, capture_output=True, text=True, check=check
        )
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.CalledProcessError as e:
        return False, e.stdout, e.stderr


def setup_git_hooks():
    """Install git hooks by moving .githooks and .gates to .git/"""
    print_header("Setting up Git Hooks")

    # Check if source folders exist
    if not Path(".githooks").exists():
        print("❌ Error: .githooks folder not found!")
        return False

    if not Path(".gates").exists():
        print("❌ Error: .gates folder not found!")
        return False

    # Create directories in .git
    print("Creating directories in .git/...")
    Path(".git/hooks/scripts").mkdir(parents=True, exist_ok=True)
    Path(".git/gates").mkdir(parents=True, exist_ok=True)

    # Copy hook files
    print("Copying hook files...")
    hook_files = [
        "pre-commit",
        "pre-commit.cmd",
        "pre-push",
        "pre-push.cmd",
        "commit-msg",
        "commit-msg.cmd",
    ]
    for hook in hook_files:
        src = Path(".githooks") / hook
        dst = Path(".git/hooks") / hook
        if src.exists():
            shutil.copy2(src, dst)
            # Make executable on Unix
            if platform.system() != "Windows" and not hook.endswith(".cmd"):
                os.chmod(dst, 0o755)

    # Copy gate scripts
    print("Copying gate scripts...")
    scripts_src = Path(".githooks/scripts")
    scripts_dst = Path(".git/hooks/scripts")
    if scripts_src.exists():
        for script in scripts_src.glob("*.mjs"):
            shutil.copy2(script, scripts_dst / script.name)

    # Copy gates config
    print("Copying gates config...")
    config_src = Path(".gates/config.json")
    config_dst = Path(".git/gates/config.json")
    if config_src.exists():
        shutil.copy2(config_src, config_dst)

    # Copy gitleaks config if exists
    if Path(".gitleaks.toml").exists():
        shutil.copy2(".gitleaks.toml", ".git/gitleaks.toml")

    # Delete source folders
    print("Cleaning up source folders...")
    shutil.rmtree(".githooks", ignore_errors=True)
    shutil.rmtree(".gates", ignore_errors=True)

    print("\n✅ Git hooks installed successfully!")
    print("   Hooks are now active in .git/hooks/")
    print("   Source folders (.githooks and .gates) have been removed.\n")
    return True


def setup_django_project():
    """Setup Django project (install dependencies, migrations, etc.)"""
    print_header("Setting up Django Project")

    # Install dependencies
    print("Installing Python dependencies...")
    success, stdout, stderr = run_command(
        f"{sys.executable} -m pip install -r requirements.txt"
    )
    if not success:
        print(f"⚠️  Warning: Failed to install dependencies\n{stderr}")
    else:
        print("✅ Dependencies installed")

    # Run migrations
    print("\nRunning database migrations...")
    success, stdout, stderr = run_command(f"{sys.executable} manage.py migrate")
    if not success:
        print(f"⚠️  Warning: Migrations failed\n{stderr}")
    else:
        print("✅ Migrations completed")

    print("\n✅ Django project setup complete!\n")
    return True


def main():
    """Main setup function"""
    print_header("Project Setup - django2")
    print("This script will:")
    print("  1. Install git hooks")
    print("  2. Setup project dependencies")
    print("  3. Initialize database")

    # Setup git hooks
    if not setup_git_hooks():
        print("\n❌ Git hooks setup failed!")
        sys.exit(1)

    # Setup project based on type
    setup_django_project()

    print_header("Setup Complete!")
    print("Your project is ready to use.\n")
    print("Next steps:")
    print("  • Run: python manage.py runserver")
    print("  • Create superuser: python manage.py createsuperuser")
    print()


if __name__ == "__main__":
    main()
