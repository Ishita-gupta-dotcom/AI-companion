#!/bin/bash

# Navigate to project directory
cd /Users/ishitagupta/Documents/project2

# Initialize git repository
git init

# Add all files
git add .

# Set git user configuration
git config user.name "Ishita Gupta"
git config user.email "ishita@example.com"

# Create initial commit
git commit -m "Initial commit: AI Companion App with multiple personas and chat interface"

# Add remote repository
git remote add origin https://github.com/Ishita-gupta-dotcom/ai-companion.git

# Push to GitHub
git branch -M main
git push -u origin main

echo "✅ AI Companion App successfully pushed to GitHub!"
echo "🌐 Repository: https://github.com/Ishita-gupta-dotcom/ai-companion"
