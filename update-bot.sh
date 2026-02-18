#!/bin/bash

echo "🔄 Updating User Info Bot..."

cd /root/user-info-bot

# Pull latest code
git pull

# Activate venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Restart bot
pm2 restart user-info-bot

echo "✅ Update complete!"
pm2 logs user-info-bot --lines 20