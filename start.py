#!/usr/bin/env python3
"""
NEXUS LEGENDS ULTIMATE - UNIFIED LAUNCHER FOR RENDER
Runs both Discord Bot AND Web Dashboard together
"""

import os
import sys
import asyncio
from threading import Thread
import time

def run_dashboard():
    """Run Flask dashboard in background thread"""
    print("🌐 Starting Web Dashboard...")
    time.sleep(3)  # Wait for bot to initialize database
    
    try:
        from dashboard import app
        port = int(os.getenv('PORT', 10000))
        
        print(f"\n{'='*70}")
        print(f"✅ WEB DASHBOARD STARTED")
        print(f"{'='*70}")
        print(f"🌐 Access at: https://your-app-name.onrender.com")
        print(f"🔑 Password: {os.getenv('DASHBOARD_PASSWORD', 'admin123')}")
        print(f"{'='*70}\n")
        
        app.run(host='0.0.0.0', port=port, debug=False, use_reloader=False)
    except Exception as e:
        print(f"❌ Dashboard error: {e}")
        import traceback
        traceback.print_exc()

def run_bot():
    """Run Discord bot"""
    print("""
╔══════════════════════════════════════════════════════════════════╗
║              NEXUS LEGENDS ULTIMATE v3.0.0                       ║
║                  RENDER DUAL SERVICE MODE                        ║
║           Discord Bot + Web Dashboard Running                    ║
╚══════════════════════════════════════════════════════════════════╝
    """)
    
    print("🤖 Starting Discord Bot...\n")
    
    try:
        # Check for token
        TOKEN = os.getenv('DISCORD_BOT_TOKEN')
        if not TOKEN or TOKEN == 'YOUR_TOKEN_HERE':
            print("\n❌ ERROR: DISCORD_BOT_TOKEN environment variable not set!")
            print("\nIn Render Dashboard:")
            print("1. Go to your service")
            print("2. Environment → Add Environment Variable")
            print("3. Key: DISCORD_BOT_TOKEN")
            print("4. Value: Your Discord bot token")
            print("5. Save and redeploy")
            sys.exit(1)
        
        # Import and run bot
        import bot
        
        print(f"\n{'='*70}")
        print(f"✅ BOT CONFIGURATION LOADED")
        print(f"{'='*70}")
        print(f"📊 Prefix: {bot.Config.PREFIX}")
        print(f"👑 Owner ID: {bot.Config.OWNER_ID}")
        print(f"{'='*70}\n")
        
        # Run the bot
        bot.bot.run(TOKEN)
        
    except Exception as e:
        print(f"\n❌ Bot error: {e}")
        import traceback
        traceback.print_exc()
        print("\n💡 Common fixes:")
        print("   1. Check DISCORD_BOT_TOKEN in Render environment variables")
        print("   2. Enable all 3 intents in Discord Developer Portal")
        print("   3. Set BOT_OWNER_ID environment variable")
        sys.exit(1)

if __name__ == "__main__":
    # Start dashboard in background thread
    dashboard_thread = Thread(target=run_dashboard, daemon=True, name="Dashboard")
    dashboard_thread.start()
    
    # Run bot in main thread (blocks until bot stops)
    run_bot()
