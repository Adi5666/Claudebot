#!/bin/bash
# NEXUS ULTIMATE - ONE-COMMAND SETUP SCRIPT
# Run this on Termux: bash COMPLETE_SETUP.sh

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║       NEXUS LEGENDS ULTIMATE - AUTO SETUP                 ║"
echo "╚═══════════════════════════════════════════════════════════╝"

# Update packages
echo "📦 Updating system packages..."
pkg update -y && pkg upgrade -y

# Install Python
echo "🐍 Installing Python..."
pkg install python -y

# Install required packages
echo "📚 Installing Python packages..."
pip install --upgrade pip
pip install discord.py aiosqlite aiohttp Pillow python-dotenv flask flask-cors

# Create .env file
echo "🔑 Setting up environment..."
if [ ! -f .env ]; then
    echo "DISCORD_BOT_TOKEN=YOUR_TOKEN_HERE" > .env
    echo "WEB_DASHBOARD_PORT=8080" >> .env
    echo "WEB_DASHBOARD_SECRET=change_this_secret_key" >> .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file and add your Discord bot token!"
    echo "    Use: nano .env"
fi

# Make bot executable
chmod +x run_bot.sh

echo ""
echo "✅ Setup complete!"
echo ""
echo "📝 NEXT STEPS:"
echo "1. Edit .env and add your Discord bot token:"
echo "   nano .env"
echo ""
echo "2. Start the bot:"
echo "   ./run_bot.sh"
echo ""
echo "3. Access web dashboard:"
echo "   http://localhost:8080"
echo ""
