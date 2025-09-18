#!/bin/bash

# Navigate to project directory
cd /Users/ishitagupta/Documents/project2

echo "🚀 Creating and pushing AI Companion App to GitHub..."

# Initialize git repository
echo "📁 Initializing git repository..."
git init

# Add all files
echo "📝 Adding files to git..."
git add .

# Set git user configuration
echo "👤 Setting git user configuration..."
git config user.name "Ishita Gupta"
git config user.email "ishita@example.com"

# Create initial commit
echo "💾 Creating initial commit..."
git commit -m "Initial commit: AI Companion App with multiple personas and chat interface

Features:
- Multiple AI personas (Friend, Coach, Mentor, Romantic, Therapist)
- Authentic persona behaviors and contextual responses
- Crisis detection and safety features
- Community forums and group chats
- Responsive design for all devices
- Complete onboarding and customization flow"

# Add remote repository
echo "🔗 Adding GitHub remote..."
git remote add origin https://github.com/Ishita-gupta-dotcom/ai-companion.git

# Set main branch
echo "🌿 Setting main branch..."
git branch -M main

# Push to GitHub
echo "⬆️ Pushing to GitHub..."
git push -u origin main

echo ""
echo "✅ AI Companion App successfully pushed to GitHub!"
echo "🌐 Repository: https://github.com/Ishita-gupta-dotcom/ai-companion"
echo ""
echo "📋 Repository includes:"
echo "   • Landing page with persona selection"
echo "   • Enhanced chat interface with authentic AI behaviors"
echo "   • Complete onboarding and customization flow"
echo "   • Community forums and group chats"
echo "   • Crisis detection and safety features"
echo "   • Responsive design for all devices"
echo "   • Comprehensive documentation"
echo ""
echo "🎉 Your AI Companion App is now live on GitHub!"
