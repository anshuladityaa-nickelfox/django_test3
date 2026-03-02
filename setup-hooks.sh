#!/bin/bash
# Setup git hooks for this project
# Run this after cloning the repository

echo "Setting up git hooks..."
echo ""

# Create directories in .git
mkdir -p .git/hooks/scripts
mkdir -p .git/gates

# Copy hook entry points
echo "Copying hook files..."
cp -f .githooks/pre-commit .git/hooks/pre-commit
cp -f .githooks/pre-commit.cmd .git/hooks/pre-commit.cmd
cp -f .githooks/pre-push .git/hooks/pre-push
cp -f .githooks/pre-push.cmd .git/hooks/pre-push.cmd
cp -f .githooks/commit-msg .git/hooks/commit-msg
cp -f .githooks/commit-msg.cmd .git/hooks/commit-msg.cmd

# Make hooks executable
chmod +x .git/hooks/pre-commit
chmod +x .git/hooks/pre-push
chmod +x .git/hooks/commit-msg

# Copy all gate scripts
echo "Copying gate scripts..."
cp -f .githooks/scripts/*.mjs .git/hooks/scripts/

# Copy gates config
echo "Copying gates config..."
cp -f .gates/config.json .git/gates/config.json

# Copy gitleaks config if exists
if [ -f .gitleaks.toml ]; then
    cp -f .gitleaks.toml .git/gitleaks.toml
fi

# Delete source folders after copying
echo "Cleaning up source folders..."
rm -rf .githooks
rm -rf .gates

echo ""
echo "✅ Git hooks installed successfully!"
echo ""
echo "Hooks are now active in .git/hooks/"
echo "Gate scripts are in .git/hooks/scripts/"
echo "Gate config is in .git/gates/config.json"
echo ""
echo "Source folders (.githooks and .gates) have been removed from project root."
