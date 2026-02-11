# 🎮 NEXUS LEGENDS ULTIMATE

> **The Most Advanced Discord Gaming Bot Ever Created**

[![Version](https://img.shields.io/badge/version-3.0.0-blue.svg)](https://github.com/yourusername/nexus-legends)
[![Discord](https://img.shields.io/badge/discord-online-green.svg)](https://discord.gg/your-invite)
[![License](https://img.shields.io/badge/license-MIT-purple.svg)](LICENSE)

---

## 🌟 Features

### 🎯 Core Gameplay
- **50+ Unique Creatures** with complete stat systems (HP, ATK, DEF, SPD, Sp.ATK, Sp.DEF)
- **Advanced Battle System** with turn-based combat, critical hits, abilities, and strategy
- **Shiny System** (1/4096 chance) - ultra-rare color variants
- **Evolution Mechanics** - creatures evolve at specific levels
- **Nature System** (25 natures) affecting stats
- **IV/EV System** - Individual and Effort Values for competitive depth
- **Ability System** - Special powers that affect battles

### 💰 Economy & Trading
- **Dual Currency** - Coins (free) and Gems (premium)
- **Complete Shop** - 100+ items including potions, boosts, evolution stones
- **Trading System** - Safe player-to-player trades
- **Auction House** - List creatures for auction
- **Market System** - Buy/sell creatures globally

### ⚔️ Battle & Competition
- **PvP Battles** - Challenge other players
- **Ranked System** - ELO-based competitive matchmaking
- **Tournaments** - Automated bracket tournaments with prizes
- **Raid Battles** - Team up against powerful bosses
- **Battle History** - Full logs of every battle

### 🏰 Social Features
- **Guild System** - Create and join clans
- **Guild Wars** - Compete against other guilds
- **Friends List** - Add friends and track their progress
- **Leaderboards** - Multiple categories (level, wins, collection, etc.)
- **Referral System** - Invite friends for rewards

### 📜 Progression
- **Quest System** - Daily, weekly, and monthly quests
- **Achievement System** - 50+ achievements to unlock
- **Prestige System** - Reset for permanent bonuses
- **Level System** (1-100) with exponential XP scaling
- **Title System** - Unlock titles based on accomplishments

### 👑 Premium Features
- **VIP Tiers** - Multiple premium tiers with increasing benefits
- **2x Rewards** - Double daily coins and gems
- **Exclusive Creatures** - Premium-only legendary creatures
- **Boosters** - XP and coin multipliers
- **Custom Profile** - Badges, colors, and customization
- **Priority Support** - Fast-track support

### 🛡️ Staff System (Hierarchical)
- **Owner** (You) - Full control, all permissions
- **Admins** - Ban, give items, manage economy, create tournaments
- **Moderators** - Kick, mute, warn, moderate trades
- **Helpers** - Assist users, view reports

### 🔒 Security & Anti-Cheat
- **Rate Limiting** - Prevents spam and abuse
- **Auto-Ban System** - Automatic bans for repeated violations
- **Audit Logs** - Complete staff action logging
- **Anti-Cheat Detection** - Flags suspicious behavior
- **Violation Tracking** - Progressive punishment system

### 🌐 Web Dashboard
- **Real-Time Stats** - Live bot statistics
- **User Management** - View and manage users
- **Database Viewer** - Browse all data
- **Command Logs** - Track staff actions
- **Economy Controls** - Manage coins, gems, items

---

## 🚀 Quick Start (5 Minutes)

### For Termux (Android)
```bash
# 1. Download and extract
cd ~/storage/downloads
# (extract the zip file here)
cd nexus_ultimate

# 2. Run auto-setup
bash COMPLETE_SETUP.sh

# 3. Add your bot token
nano .env
# Change YOUR_TOKEN_HERE to your actual token
# Press Ctrl+X, Y, Enter to save

# 4. Start the bot!
./run_bot.sh
```

### For Windows/Mac/Linux
```bash
# 1. Navigate to bot folder
cd nexus_ultimate

# 2. Install Python 3.8+ if not installed
# Windows: Download from python.org
# Mac: brew install python3
# Linux: sudo apt install python3 python3-pip

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment
cp .env.example .env
nano .env  # or use any text editor
# Add your bot token

# 5. Run the bot
python bot.py
```

---

## 📝 Complete Setup Guide

### Step 1: Create Discord Bot

1. Go to [Discord Developer Portal](https://discord.com/developers/applications)
2. Click "New Application" and give it a name
3. Go to "Bot" tab and click "Add Bot"
4. **CRITICAL:** Enable ALL THREE Intents:
   - ✅ Presence Intent
   - ✅ Server Members Intent
   - ✅ Message Content Intent
5. Click "Reset Token" and copy your token
6. Save it securely!

### Step 2: Configure Bot

1. **Edit `.env` file:**
   ```env
   DISCORD_BOT_TOKEN=your_token_here
   BOT_OWNER_ID=your_discord_user_id
   ```

2. **Get your Discord User ID:**
   - Enable Developer Mode in Discord (Settings > Advanced)
   - Right-click your name > Copy ID
   - Paste in `.env` as BOT_OWNER_ID

3. **IMPORTANT: Edit `bot.py` line 64:**
   ```python
   OWNER_ID = 123456789012345678  # Replace with your ID
   ```

### Step 3: Invite Bot to Server

1. Go to "OAuth2" > "URL Generator" in Developer Portal
2. Select Scopes:
   - ✅ bot
   - ✅ applications.commands
3. Select Permissions (or just check "Administrator"):
   - Send Messages
   - Embed Links
   - Attach Files
   - Read Message History
   - Add Reactions
   - Use External Emojis
   - Manage Messages
4. Copy URL and open in browser
5. Select your server and authorize

### Step 4: First Run

1. **Start the bot:**
   ```bash
   python bot.py
   # or
   ./run_bot.sh
   ```

2. **In Discord, run:**
   ```
   nx!setowner
   ```
   This grants you full owner permissions!

3. **Test it:**
   ```
   nx!start    # Choose your starter
   nx!help     # View all commands
   nx!summon   # Catch a creature
   ```

---

## 🎮 Command Guide

### Essential Commands
```
nx!start              - Begin your journey
nx!help               - View all commands
nx!profile [@user]    - View profile
nx!daily              - Claim daily rewards
nx!summon             - Summon a creature
nx!collection [page]  - View your creatures
nx!info <id>          - Detailed creature info
```

### Battle Commands
```
nx!battle @user       - Challenge someone
nx!ranked             - Ranked match
nx!tournament         - Join tournament
nx!raid               - Join raid boss
nx!duel @user <bet>   - Bet battle
```

### Economy
```
nx!shop               - View shop
nx!buy <id> [qty]     - Purchase item
nx!sell <id>          - Sell creature
nx!trade @user        - Trade with player
nx!market             - View marketplace
nx!auction <id> <price> - Auction creature
```

### Social
```
nx!guild create       - Create a guild
nx!guild join <name>  - Join guild
nx!leaderboard [cat]  - View leaderboard
nx!friends add @user  - Add friend
nx!quests             - View quests
nx!achievements       - View achievements
```

### Admin Commands (Owner/Admin Only)
```
nx!givecoins @user <amount>     - Give coins
nx!givegems @user <amount>      - Give gems
nx!givecreature @user <id>      - Give creature
nx!ban @user [time] [reason]    - Ban user
nx!unban <user_id>              - Unban user
nx!addadmin @user               - Add admin
nx!addmod @user                 - Add moderator
nx!logs [user]                  - View audit logs
```

---

## 🌐 Web Dashboard

### Starting Dashboard
```bash
python dashboard.py
```

Access at: `http://localhost:8080`

**Default Login:**
- Password: `admin123` (change in `.env`)

### Dashboard Features
- 📊 Real-time statistics
- 👥 User management
- 💾 Database browser
- 📜 Audit logs
- 💰 Economy controls
- 🛡️ Staff management

### Changing Dashboard Password
Edit `.env`:
```env
DASHBOARD_PASSWORD=your_new_password
```

---

## 🔧 Configuration

### Bot Settings (`bot.py`)
```python
# Line 64 - Set your Discord ID
OWNER_ID = 123456789012345678

# Economy Settings
STARTER_COINS = 10000
STARTER_GEMS = 100
SUMMON_COST = 100

# Battle Settings
CRIT_CHANCE = 0.15
CRIT_MULTIPLIER = 2.0
```

### Customization

**Add New Creatures:**
```python
# In bot.py, add to CREATURES dict:
50: {
    "name": "YourCreature",
    "type": "Fire",
    "type2": "Dragon",
    "hp": 100,
    "atk": 120,
    # ... other stats
}
```

**Adjust Rarity Rates:**
```python
RARITY_RATES = {
    "Common": 50,      # 50%
    "Uncommon": 30,    # 30%
    "Rare": 15,        # 15%
    "Epic": 4,         # 4%
    "Legendary": 0.99, # 0.99%
    "Mythic": 0.01     # 0.01%
}
```

---

## 💎 Monetization Guide

### Premium Tiers

**Tier 1 - $4.99/month:**
- 2x daily rewards
- 10% more XP
- 5 premium summons/month

**Tier 2 - $9.99/month:**
- 3x daily rewards
- 25% more XP
- 15 premium summons/month
- Exclusive creatures

**Tier 3 - $19.99/month:**
- 5x daily rewards
- 50% more XP
- Unlimited premium summons
- All exclusive content
- Custom profile features

### Implementation
1. Set up Stripe or PayPal
2. Add payment webhook
3. Update user premium status in database
4. Bot automatically applies premium benefits

---

## 🛠️ Troubleshooting

### Bot Won't Start
```
❌ Issue: "Token invalid"
✅ Fix: Check .env file, regenerate token in Discord Developer Portal

❌ Issue: "Intents not enabled"
✅ Fix: Enable all 3 intents in Developer Portal

❌ Issue: "Module not found"
✅ Fix: pip install -r requirements.txt
```

### Commands Not Working
```
❌ Issue: Bot doesn't respond
✅ Fix: Make sure Message Content Intent is enabled

❌ Issue: "Permission denied"
✅ Fix: Run nx!setowner first, update OWNER_ID in bot.py
```

### Dashboard Won't Load
```
❌ Issue: Connection refused
✅ Fix: Make sure dashboard.py is running

❌ Issue: Login fails
✅ Fix: Check DASHBOARD_PASSWORD in .env
```

---

## 📊 Scaling Guide

### For Small Servers (< 100 users)
- SQLite database (included)
- No additional setup needed

### For Medium Servers (100-1000 users)
- Add Redis for caching
- Enable connection pooling

### For Large Servers (1000+ users)
- Switch to PostgreSQL
- Use Redis caching
- Enable bot sharding
- Deploy on VPS/cloud

### Recommended Hosting
- **Free:** Replit, Railway (limited)
- **Paid:** DigitalOcean ($4/mo), AWS, GCP, Heroku

---

## 📄 File Structure

```
nexus_ultimate/
├── bot.py                 # Main bot file
├── commands.py            # All commands
├── dashboard.py           # Web dashboard
├── requirements.txt       # Dependencies
├── .env.example           # Config template
├── COMPLETE_SETUP.sh      # Auto-setup script
├── run_bot.sh             # Run script
├── README.md              # This file
└── nexus_ultimate.db      # Database (auto-created)
```

---

## 🤝 Support

Need help?
- 📧 Email: support@nexuslegends.bot
- 💬 Discord: [Join Support Server](https://discord.gg/your-invite)
- 📖 Docs: [Full Documentation](https://docs.nexuslegends.bot)

---

## 📜 License

MIT License - feel free to modify and use commercially!

---

## 🎉 You're Ready!

Your bot is now the most advanced Discord gaming bot ever created!

**Quick Checklist:**
- ✅ Bot token added to `.env`
- ✅ Owner ID set in `bot.py` (line 64)
- ✅ All intents enabled in Discord
- ✅ Bot invited to server
- ✅ `nx!setowner` command run
- ✅ Dashboard password changed

**Now dominate Discord! 🚀**

---

Made with ❤️ by **YOU** (The Ultimate Owner)

*Version 3.0.0 Ultimate Edition*
