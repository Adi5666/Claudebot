#!/bin/bash
# ═══════════════════════════════════════════════════════════════
#           NEXUS LEGENDS ULTIMATE - RUN SCRIPT
# ═══════════════════════════════════════════════════════════════

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║       NEXUS LEGENDS ULTIMATE - STARTING BOT              ║"
echo "╚═══════════════════════════════════════════════════════════╝"

# Check if .env exists
if [ ! -f .env ]; then
    echo "⚠️  .env file not found! Creating from template..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your Discord bot token!"
    echo "    Use: nano .env"
    echo ""
    exit 1
fi

# Check for Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found! Please install Python 3.8+"
    exit 1
fi

# Install dependencies if needed
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null

echo "📚 Installing/updating dependencies..."
pip install -r requirements.txt --quiet --upgrade

# Start bot
echo "🚀 Starting Nexus Legends Ultimate..."
echo ""

python3 bot.py

# If bot crashes, show error
if [ $? -ne 0 ]; then
    echo ""
    echo "❌ Bot crashed! Check the error above."
    echo "💡 Common fixes:"
    echo "   1. Check your bot token in .env"
    echo "   2. Make sure intents are enabled in Discord Developer Portal"
    echo "   3. Check bot.py line 64 - set your Owner ID"
    read -p "Press Enter to exit..."
fi
