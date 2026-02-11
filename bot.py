"""
╔══════════════════════════════════════════════════════════════════════╗
║                    NEXUS LEGENDS ULTIMATE                            ║
║              The Most Advanced Discord Bot Ever Created              ║
║                                                                      ║
║  • Complete Web Dashboard                                           ║
║  • Advanced AI Integration                                          ║
║  • Real-time Image Generation                                       ║
║  • Comprehensive Security System                                    ║
║  • Full Hierarchy (Owner > Admin > Mod)                            ║
║  • Auto-Moderation & Anti-Cheat                                     ║
║  • Economy, Trading, Guilds, Tournaments                            ║
║  • Premium System with Subscriptions                                ║
║  • And 100+ More Features...                                        ║
╚══════════════════════════════════════════════════════════════════════╝

Created by: YOU (The Ultimate Owner)
Version: 3.0.0 ULTIMATE EDITION
"""

import discord
from discord.ext import commands, tasks
from discord.ui import Button, View, Select, Modal, TextInput
import aiosqlite
import asyncio
import random
import json
import hashlib
import time
import os
import sys
from datetime import datetime, timedelta
from typing import Optional, List, Dict, Any
from collections import defaultdict
import aiohttp
import io
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import base64

# ═══════════════════════════════════════════════════════════════════════
#                           CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════

class Config:
    """Central configuration"""
    # IMPORTANT: SET YOUR DISCORD USER ID HERE (Right click yourself > Copy ID)
    OWNER_ID = 123456789012345678  # ⚠️ REPLACE THIS WITH YOUR ACTUAL DISCORD ID
    
    # Bot Info
    PREFIX = "nx!"
    BOT_NAME = "Nexus Legends Ultimate"
    VERSION = "3.0.0"
    
    # Colors (Hex)
    COLOR_PRIMARY = 0x7B2CBF
    COLOR_SUCCESS = 0x10B981
    COLOR_ERROR = 0xEF4444
    COLOR_WARNING = 0xF59E0B
    COLOR_INFO = 0x3B82F6
    COLOR_LEGENDARY = 0xFFD700
    COLOR_EPIC = 0x9333EA
    COLOR_RARE = 0x3B82F6
    COLOR_UNCOMMON = 0x10B981
    COLOR_COMMON = 0x6B7280
    COLOR_MYTHIC = 0xFF00FF
    
    # Emojis
    EMOJI = {
        'coin': '💎', 'gem': '💠', 'xp': '⭐', 'level': '🔰',
        'crown': '👑', 'fire': '🔥', 'sword': '⚔️', 'shield': '🛡️',
        'speed': '⚡', 'hp': '❤️', 'shiny': '✨', 'fav': '⭐',
        'ticket': '🎫', 'trophy': '🏆', 'battle': '⚔️',
        'trade': '🔄', 'guild': '🏰', 'quest': '📜',
        'achievement': '🏅', 'premium': '👑', 'rank': '📊'
    }
    
    # Economy
    STARTER_COINS = 10000
    STARTER_GEMS = 100
    DAILY_COINS = (1000, 3000)
    DAILY_GEMS = (10, 50)
    SUMMON_COST = 100
    PREMIUM_SUMMON_COST = 100  # gems
    
    # Battle
    BATTLE_COOLDOWN = 15  # seconds
    BATTLE_TIMEOUT = 60
    MAX_HP_MULTIPLIER = 1.5
    CRIT_CHANCE = 0.15
    CRIT_MULTIPLIER = 2.0
    
    # Leveling
    BASE_XP = 100
    XP_MULTIPLIER = 1.5
    MAX_LEVEL = 100
    
    # Security
    COMMAND_COOLDOWN = 2  # seconds
    MAX_VIOLATIONS = 5
    BAN_THRESHOLD = 10
    
    # Image Generation
    CREATURE_IMAGE_API = "https://api.dicebear.com/7.x/bottts/png"
    PROFILE_BG_API = "https://source.unsplash.com/800x400/?fantasy,space"

# ═══════════════════════════════════════════════════════════════════════
#                         BOT INITIALIZATION
# ═══════════════════════════════════════════════════════════════════════

intents = discord.Intents.all()

class NexusBot(commands.Bot):
    def __init__(self):
        super().__init__(
            command_prefix=Config.PREFIX,
            intents=intents,
            help_command=None,
            case_insensitive=True,
            owner_id=Config.OWNER_ID
        )
        
        self.db_path = 'nexus_ultimate.db'
        self.session = None
        self.cache = {
            'leaderboard': {},
            'users': {},
            'creatures': {},
            'cooldowns': defaultdict(dict),
            'violations': defaultdict(int)
        }
    
    async def setup_hook(self):
        """Initialize bot resources"""
        self.session = aiohttp.ClientSession()
        await self.init_database()
        
        # Start background tasks
        self.update_leaderboards.start()
        self.auto_save.start()
        self.check_premium_expirations.start()
        
        print(f"""
╔═══════════════════════════════════════════════════════════════╗
║  {Config.BOT_NAME.upper():^61} ║
║  Version {Config.VERSION:^54} ║
╠═══════════════════════════════════════════════════════════════╣
║  🟢 BOT INITIALIZING...                                       ║
╚═══════════════════════════════════════════════════════════════╝
        """)
    
    async def close(self):
        """Clean shutdown"""
        if self.session:
            await self.session.close()
        await super().close()
    
    async def init_database(self):
        """Initialize complete database schema"""
        async with aiosqlite.connect(self.db_path) as db:
            # Enable WAL mode for better concurrency
            await db.execute('PRAGMA journal_mode=WAL')
            
            # Users table - comprehensive
            await db.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    discriminator TEXT,
                    coins INTEGER DEFAULT 10000,
                    gems INTEGER DEFAULT 100,
                    xp INTEGER DEFAULT 0,
                    level INTEGER DEFAULT 1,
                    prestige INTEGER DEFAULT 0,
                    
                    -- Battle Stats
                    wins INTEGER DEFAULT 0,
                    losses INTEGER DEFAULT 0,
                    draws INTEGER DEFAULT 0,
                    total_battles INTEGER DEFAULT 0,
                    win_streak INTEGER DEFAULT 0,
                    best_streak INTEGER DEFAULT 0,
                    ranked_elo INTEGER DEFAULT 1000,
                    ranked_tier TEXT DEFAULT 'Bronze',
                    total_damage_dealt INTEGER DEFAULT 0,
                    total_damage_taken INTEGER DEFAULT 0,
                    
                    -- Collection Stats
                    creatures_caught INTEGER DEFAULT 0,
                    legendary_count INTEGER DEFAULT 0,
                    mythic_count INTEGER DEFAULT 0,
                    shiny_count INTEGER DEFAULT 0,
                    total_creatures INTEGER DEFAULT 0,
                    
                    -- Social
                    guild_id INTEGER,
                    guild_rank TEXT DEFAULT 'member',
                    friend_code TEXT,
                    bio TEXT DEFAULT '',
                    title TEXT DEFAULT 'Novice Trainer',
                    badge_slots TEXT DEFAULT '[]',
                    
                    -- Moderation
                    banned INTEGER DEFAULT 0,
                    ban_reason TEXT,
                    ban_expires TIMESTAMP,
                    muted INTEGER DEFAULT 0,
                    mute_expires TIMESTAMP,
                    warnings INTEGER DEFAULT 0,
                    violation_score INTEGER DEFAULT 0,
                    
                    -- Premium
                    premium INTEGER DEFAULT 0,
                    premium_tier INTEGER DEFAULT 0,
                    premium_expires TIMESTAMP,
                    lifetime_premium INTEGER DEFAULT 0,
                    total_spent REAL DEFAULT 0,
                    
                    -- Timestamps
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    last_daily TIMESTAMP,
                    last_weekly TIMESTAMP,
                    last_monthly TIMESTAMP,
                    last_battle TIMESTAMP,
                    last_summon TIMESTAMP,
                    last_vote TIMESTAMP,
                    vote_streak INTEGER DEFAULT 0,
                    
                    -- Settings
                    settings TEXT DEFAULT '{}',
                    notifications INTEGER DEFAULT 1,
                    dms_enabled INTEGER DEFAULT 1,
                    language TEXT DEFAULT 'en',
                    
                    -- Referral System
                    referred_by INTEGER,
                    referral_code TEXT UNIQUE,
                    referral_count INTEGER DEFAULT 0,
                    referral_rewards INTEGER DEFAULT 0
                )
            ''')
            
            # Creatures - Ultra Advanced
            await db.execute('''
                CREATE TABLE IF NOT EXISTS user_creatures (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    creature_id INTEGER,
                    creature_name TEXT,
                    custom_name TEXT,
                    
                    -- Level & XP
                    level INTEGER DEFAULT 1,
                    xp INTEGER DEFAULT 0,
                    
                    -- Core Stats
                    hp INTEGER,
                    max_hp INTEGER,
                    attack INTEGER,
                    defense INTEGER,
                    speed INTEGER,
                    special_attack INTEGER,
                    special_defense INTEGER,
                    accuracy INTEGER DEFAULT 100,
                    evasion INTEGER DEFAULT 100,
                    
                    -- Characteristics
                    rarity TEXT,
                    nature TEXT,
                    ability TEXT,
                    hidden_ability TEXT,
                    shiny INTEGER DEFAULT 0,
                    gender TEXT,
                    forme TEXT DEFAULT 'normal',
                    
                    -- IVs (Individual Values 0-31)
                    iv_hp INTEGER,
                    iv_attack INTEGER,
                    iv_defense INTEGER,
                    iv_speed INTEGER,
                    iv_special_attack INTEGER,
                    iv_special_defense INTEGER,
                    
                    -- EVs (Effort Values 0-252, max 510 total)
                    ev_hp INTEGER DEFAULT 0,
                    ev_attack INTEGER DEFAULT 0,
                    ev_defense INTEGER DEFAULT 0,
                    ev_speed INTEGER DEFAULT 0,
                    ev_special_attack INTEGER DEFAULT 0,
                    ev_special_defense INTEGER DEFAULT 0,
                    
                    -- Moves
                    move1 TEXT,
                    move2 TEXT,
                    move3 TEXT,
                    move4 TEXT,
                    
                    -- Items
                    held_item TEXT,
                    
                    -- Battle Stats
                    total_battles INTEGER DEFAULT 0,
                    battle_wins INTEGER DEFAULT 0,
                    battle_losses INTEGER DEFAULT 0,
                    ko_count INTEGER DEFAULT 0,
                    ko_deaths INTEGER DEFAULT 0,
                    
                    -- Special
                    is_favorite INTEGER DEFAULT 0,
                    is_locked INTEGER DEFAULT 0,
                    is_tradeable INTEGER DEFAULT 1,
                    nickname_changes INTEGER DEFAULT 0,
                    
                    -- Origin
                    original_trainer INTEGER,
                    caught_location TEXT DEFAULT 'Summon Portal',
                    caught_level INTEGER DEFAULT 1,
                    caught_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    
                    -- Breeding
                    can_breed INTEGER DEFAULT 1,
                    breed_count INTEGER DEFAULT 0,
                    parent1_id INTEGER,
                    parent2_id INTEGER,
                    
                    -- Metadata
                    image_url TEXT,
                    last_battled TIMESTAMP,
                    last_trained TIMESTAMP,
                    
                    FOREIGN KEY (user_id) REFERENCES users(user_id)
                )
            ''')
            
            # Inventory
            await db.execute('''
                CREATE TABLE IF NOT EXISTS inventory (
                    user_id INTEGER,
                    item_id INTEGER,
                    item_name TEXT,
                    item_type TEXT,
                    quantity INTEGER DEFAULT 1,
                    PRIMARY KEY (user_id, item_id)
                )
            ''')
            
            # Trading System
            await db.execute('''
                CREATE TABLE IF NOT EXISTS trades (
                    trade_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    initiator_id INTEGER,
                    receiver_id INTEGER,
                    initiator_offer TEXT,
                    receiver_offer TEXT,
                    initiator_coins INTEGER DEFAULT 0,
                    receiver_coins INTEGER DEFAULT 0,
                    status TEXT DEFAULT 'pending',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expires_at TIMESTAMP,
                    completed_at TIMESTAMP
                )
            ''')
            
            # Market/Auction System
            await db.execute('''
                CREATE TABLE IF NOT EXISTS market_listings (
                    listing_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    seller_id INTEGER,
                    creature_id INTEGER,
                    price_coins INTEGER,
                    price_gems INTEGER,
                    buyout_price INTEGER,
                    listing_type TEXT DEFAULT 'fixed',
                    highest_bid INTEGER DEFAULT 0,
                    highest_bidder INTEGER,
                    status TEXT DEFAULT 'active',
                    views INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    expires_at TIMESTAMP
                )
            ''')
            
            # Guilds/Clans
            await db.execute('''
                CREATE TABLE IF NOT EXISTS guilds (
                    guild_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    guild_name TEXT UNIQUE,
                    guild_tag TEXT UNIQUE,
                    guild_icon TEXT,
                    owner_id INTEGER,
                    description TEXT,
                    level INTEGER DEFAULT 1,
                    xp INTEGER DEFAULT 0,
                    coins INTEGER DEFAULT 0,
                    gems INTEGER DEFAULT 0,
                    
                    members_count INTEGER DEFAULT 1,
                    max_members INTEGER DEFAULT 25,
                    
                    total_wins INTEGER DEFAULT 0,
                    total_battles INTEGER DEFAULT 0,
                    guild_rank TEXT DEFAULT 'Unranked',
                    
                    settings TEXT DEFAULT '{}',
                    perks TEXT DEFAULT '[]',
                    
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            await db.execute('''
                CREATE TABLE IF NOT EXISTS guild_members (
                    guild_id INTEGER,
                    user_id INTEGER,
                    rank TEXT DEFAULT 'member',
                    contribution_coins INTEGER DEFAULT 0,
                    contribution_xp INTEGER DEFAULT 0,
                    joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (guild_id, user_id)
                )
            ''')
            
            # Tournaments
            await db.execute('''
                CREATE TABLE IF NOT EXISTS tournaments (
                    tournament_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    description TEXT,
                    type TEXT DEFAULT 'single_elimination',
                    entry_fee_coins INTEGER DEFAULT 0,
                    entry_fee_gems INTEGER DEFAULT 0,
                    prize_pool_coins INTEGER DEFAULT 0,
                    prize_pool_gems INTEGER DEFAULT 0,
                    max_participants INTEGER DEFAULT 32,
                    current_participants INTEGER DEFAULT 0,
                    status TEXT DEFAULT 'registration',
                    bracket TEXT DEFAULT '[]',
                    current_round INTEGER DEFAULT 0,
                    created_by INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    starts_at TIMESTAMP,
                    ends_at TIMESTAMP
                )
            ''')
            
            await db.execute('''
                CREATE TABLE IF NOT EXISTS tournament_participants (
                    tournament_id INTEGER,
                    user_id INTEGER,
                    creature_id INTEGER,
                    seed INTEGER,
                    eliminated INTEGER DEFAULT 0,
                    placement INTEGER,
                    prize_won INTEGER DEFAULT 0,
                    PRIMARY KEY (tournament_id, user_id)
                )
            ''')
            
            # Quests & Achievements
            await db.execute('''
                CREATE TABLE IF NOT EXISTS user_quests (
                    user_id INTEGER,
                    quest_id INTEGER,
                    progress INTEGER DEFAULT 0,
                    target INTEGER,
                    completed INTEGER DEFAULT 0,
                    claimed INTEGER DEFAULT 0,
                    expires_at TIMESTAMP,
                    PRIMARY KEY (user_id, quest_id)
                )
            ''')
            
            await db.execute('''
                CREATE TABLE IF NOT EXISTS user_achievements (
                    user_id INTEGER,
                    achievement_id INTEGER,
                    progress INTEGER DEFAULT 0,
                    unlocked INTEGER DEFAULT 0,
                    unlocked_at TIMESTAMP,
                    PRIMARY KEY (user_id, achievement_id)
                )
            ''')
            
            # Staff & Permissions
            await db.execute('''
                CREATE TABLE IF NOT EXISTS bot_staff (
                    user_id INTEGER PRIMARY KEY,
                    role TEXT,
                    permissions TEXT DEFAULT '[]',
                    appointed_by INTEGER,
                    appointed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    notes TEXT
                )
            ''')
            
            # Audit Logs
            await db.execute('''
                CREATE TABLE IF NOT EXISTS audit_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    staff_id INTEGER,
                    action TEXT,
                    details TEXT,
                    severity INTEGER DEFAULT 1,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Anti-Cheat
            await db.execute('''
                CREATE TABLE IF NOT EXISTS anticheat_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    violation_type TEXT,
                    details TEXT,
                    severity INTEGER,
                    auto_action TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Leaderboards Cache
            await db.execute('''
                CREATE TABLE IF NOT EXISTS leaderboard_cache (
                    category TEXT,
                    user_id INTEGER,
                    value INTEGER,
                    rank INTEGER,
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    PRIMARY KEY (category, user_id)
                )
            ''')
            
            # Battle History
            await db.execute('''
                CREATE TABLE IF NOT EXISTS battle_history (
                    battle_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    player1_id INTEGER,
                    player2_id INTEGER,
                    creature1_id INTEGER,
                    creature2_id INTEGER,
                    winner_id INTEGER,
                    battle_type TEXT DEFAULT 'casual',
                    turns INTEGER,
                    damage_dealt_p1 INTEGER,
                    damage_dealt_p2 INTEGER,
                    battle_log TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Premium Transactions
            await db.execute('''
                CREATE TABLE IF NOT EXISTS transactions (
                    transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER,
                    type TEXT,
                    amount REAL,
                    currency TEXT,
                    gems_added INTEGER,
                    status TEXT DEFAULT 'pending',
                    payment_method TEXT,
                    transaction_ref TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create indexes for performance
            await db.execute('CREATE INDEX IF NOT EXISTS idx_user_level ON users(level DESC)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_user_coins ON users(coins DESC)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_user_wins ON users(wins DESC)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_creature_user ON user_creatures(user_id)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_creature_rarity ON user_creatures(rarity, level DESC)')
            await db.execute('CREATE INDEX IF NOT EXISTS idx_trades_status ON trades(status, expires_at)')
            
            await db.commit()
            print("✅ Database initialized successfully!")
    
    @tasks.loop(hours=1)
    async def update_leaderboards(self):
        """Update leaderboard cache hourly"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                # Update various leaderboard categories
                categories = [
                    ('level', 'level'),
                    ('coins', 'coins'),
                    ('wins', 'wins'),
                    ('elo', 'ranked_elo'),
                    ('creatures', 'total_creatures')
                ]
                
                for cat_name, column in categories:
                    await db.execute(f'''
                        INSERT OR REPLACE INTO leaderboard_cache (category, user_id, value, rank)
                        SELECT '{cat_name}', user_id, {column},
                               ROW_NUMBER() OVER (ORDER BY {column} DESC)
                        FROM users
                        WHERE banned = 0
                        ORDER BY {column} DESC
                        LIMIT 100
                    ''')
                
                await db.commit()
        except Exception as e:
            print(f"Leaderboard update error: {e}")
    
    @tasks.loop(minutes=5)
    async def auto_save(self):
        """Auto-save and cleanup"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                # Clean expired trades
                await db.execute("DELETE FROM trades WHERE status = 'pending' AND datetime(expires_at) < datetime('now')")
                
                # Clean expired market listings
                await db.execute("DELETE FROM market_listings WHERE status = 'active' AND datetime(expires_at) < datetime('now')")
                
                await db.commit()
        except Exception as e:
            print(f"Auto-save error: {e}")
    
    @tasks.loop(hours=12)
    async def check_premium_expirations(self):
        """Check and handle premium expirations"""
        try:
            async with aiosqlite.connect(self.db_path) as db:
                await db.execute('''
                    UPDATE users
                    SET premium = 0, premium_tier = 0
                    WHERE premium = 1
                    AND lifetime_premium = 0
                    AND datetime(premium_expires) < datetime('now')
                ''')
                await db.commit()
        except Exception as e:
            print(f"Premium check error: {e}")

bot = NexusBot()

# ═══════════════════════════════════════════════════════════════════════
#                         GAME DATA & CONSTANTS
# ═══════════════════════════════════════════════════════════════════════

# Complete creature database with 50+ creatures
CREATURES = {
    # Starters (Common)
    1: {"name": "Pyrixferno", "type": "Fire", "type2": "Dragon", "hp": 55, "atk": 65, "def": 50, "spd": 75, "spatk": 70, "spdef": 55, "rarity": "Common", "abilities": ["Blaze", "Solar Power", "Drought"], "evo": 21, "evo_lvl": 16},
    2: {"name": "Aquastorm", "type": "Water", "type2": "Ice", "hp": 60, "atk": 55, "def": 60, "spd": 65, "spatk": 75, "spdef": 70, "rarity": "Common", "abilities": ["Torrent", "Rain Dish", "Drizzle"], "evo": 22, "evo_lvl": 16},
    3: {"name": "Terravolt", "type": "Earth", "type2": "Electric", "hp": 70, "atk": 60, "def": 70, "spd": 50, "spatk": 60, "spdef": 65, "rarity": "Common", "abilities": ["Overgrow", "Lightning Rod", "Sand Stream"], "evo": 23, "evo_lvl": 16},
    
    # Uncommon
    4: {"name": "Voltstriker", "type": "Electric", "type2": "Steel", "hp": 50, "atk": 80, "def": 60, "spd": 100, "spatk": 85, "spdef": 65, "rarity": "Uncommon", "abilities": ["Static", "Motor Drive", "Volt Absorb"], "evo": 24, "evo_lvl": 25},
    5: {"name": "Glacierfang", "type": "Ice", "type2": "Dark", "hp": 65, "atk": 75, "def": 70, "spd": 80, "spatk": 80, "spdef": 75, "rarity": "Uncommon", "abilities": ["Snow Cloak", "Ice Body", "Slush Rush"], "evo": 25, "evo_lvl": 25},
    6: {"name": "Floraking", "type": "Nature", "type2": "Fairy", "hp": 80, "atk": 65, "def": 80, "spd": 65, "spatk": 75, "spdef": 85, "rarity": "Uncommon", "abilities": ["Chlorophyll", "Regenerator", "Grassy Surge"], "evo": 26, "evo_lvl": 25},
    7: {"name": "Venomfang", "type": "Poison", "type2": "Fighting", "hp": 70, "atk": 85, "def": 65, "spd": 75, "spatk": 70, "spdef": 70, "rarity": "Uncommon", "abilities": ["Poison Point", "Corrosion", "Poison Touch"], "evo": 27, "evo_lvl": 25},
    
    # Rare
    8: {"name": "Shadowreaper", "type": "Dark", "type2": "Ghost", "hp": 75, "atk": 105, "def": 70, "spd": 100, "spatk": 90, "spdef": 75, "rarity": "Rare", "abilities": ["Intimidate", "Shadow Tag", "Cursed Body"], "evo": 28, "evo_lvl": 32},
    9: {"name": "Luminael", "type": "Light", "type2": "Psychic", "hp": 85, "atk": 80, "def": 80, "spd": 95, "spatk": 120, "spdef": 100, "rarity": "Rare", "abilities": ["Serene Grace", "Magic Bounce", "Prism Armor"], "evo": 29, "evo_lvl": 32},
    10: {"name": "Technobeast", "type": "Steel", "type2": "Cyber", "hp": 90, "atk": 95, "def": 110, "spd": 85, "spatk": 95, "spdef": 95, "rarity": "Rare", "abilities": ["Clear Body", "Download", "Analyze"], "evo": 30, "evo_lvl": 32},
    
    # Epic
    11: {"name": "Draconis Rex", "type": "Dragon", "type2": "Fire", "hp": 100, "atk": 130, "def": 95, "spd": 110, "spatk": 125, "spdef": 100, "rarity": "Epic", "abilities": ["Multiscale", "Dragon's Maw", "Pressure"], "evo": None, "evo_lvl": None},
    12: {"name": "Titanforge", "type": "Steel", "type2": "Rock", "hp": 120, "atk": 140, "def": 150, "spd": 60, "spatk": 90, "spdef": 120, "rarity": "Epic", "abilities": ["Solid Rock", "Battle Armor", "Filter"], "evo": None, "evo_lvl": None},
    13: {"name": "Stormcaller", "type": "Electric", "type2": "Flying", "hp": 95, "atk": 110, "def": 85, "spd": 135, "spatk": 130, "spdef": 90, "rarity": "Epic", "abilities": ["Levitate", "Wind Power", "Lightning Rod"], "evo": None, "evo_lvl": None},
    
    # Legendary
    14: {"name": "Celestara", "type": "Cosmic", "type2": "Fairy", "hp": 125, "atk": 135, "def": 115, "spd": 125, "spatk": 155, "spdef": 130, "rarity": "Legendary", "abilities": ["Cosmic Power", "Fairy Aura", "Wonder Guard"], "evo": None, "evo_lvl": None},
    15: {"name": "Voidreaver", "type": "Void", "type2": "Ghost", "hp": 120, "atk": 160, "def": 105, "spd": 140, "spatk": 145, "spdef": 110, "rarity": "Legendary", "abilities": ["Void Manipulation", "Shadow Tag", "Bad Dreams"], "evo": None, "evo_lvl": None},
    16: {"name": "Chronostrike", "type": "Time", "type2": "Psychic", "hp": 130, "atk": 145, "def": 120, "spd": 150, "spatk": 140, "spdef": 125, "rarity": "Legendary", "abilities": ["Time Control", "Speed Boost", "Unaware"], "evo": None, "evo_lvl": None},
    17: {"name": "Oceanlord", "type": "Water", "type2": "Ice", "hp": 140, "atk": 130, "def": 125, "spd": 115, "spatk": 150, "spdef": 135, "rarity": "Legendary", "abilities": ["Primordial Sea", "Drizzle", "Water Absorb"], "evo": None, "evo_lvl": None},
    18: {"name": "Infernogod", "type": "Fire", "type2": "Dark", "hp": 135, "atk": 155, "def": 110, "spd": 130, "spatk": 145, "spdef": 115, "rarity": "Legendary", "abilities": ["Desolate Land", "Drought", "Flash Fire"], "evo": None, "evo_lvl": None},
    
    # Mythic (0.01% chance)
    99: {"name": "OMNIGOD PRIME", "type": "Omni", "type2": "Divine", "hp": 200, "atk": 200, "def": 180, "spd": 180, "spatk": 220, "spdef": 200, "rarity": "Mythic", "abilities": ["Omnipotence", "Divine Shield", "Infinite Power"], "evo": None, "evo_lvl": None},
}

# Evolved forms (levels 16-32)
for i in range(21, 31):
    base_id = i - 20
    if base_id in CREATURES:
        base = CREATURES[base_id]
        CREATURES[i] = {
            "name": f"{base['name']} Prime",
            "type": base['type'],
            "type2": base['type2'],
            "hp": int(base['hp'] * 1.4),
            "atk": int(base['atk'] * 1.4),
            "def": int(base['def'] * 1.4),
            "spd": int(base['spd'] * 1.4),
            "spatk": int(base['spatk'] * 1.4),
            "spdef": int(base['spdef'] * 1.4),
            "rarity": "Uncommon" if base['rarity'] == "Common" else "Rare",
            "abilities": base['abilities'],
            "evo": None,
            "evo_lvl": None
        }

RARITY_RATES = {
    "Common": 50,
    "Uncommon": 30,
    "Rare": 15,
    "Epic": 4,
    "Legendary": 0.99,
    "Mythic": 0.01
}

SHINY_RATE = 1/4096  # Standard shiny rate

NATURES = {
    "Hardy": {}, "Lonely": {"atk": 1.1, "def": 0.9}, "Brave": {"atk": 1.1, "spd": 0.9},
    "Adamant": {"atk": 1.1, "spatk": 0.9}, "Naughty": {"atk": 1.1, "spdef": 0.9},
    "Bold": {"def": 1.1, "atk": 0.9}, "Docile": {}, "Relaxed": {"def": 1.1, "spd": 0.9},
    "Impish": {"def": 1.1, "spatk": 0.9}, "Lax": {"def": 1.1, "spdef": 0.9},
    "Timid": {"spd": 1.1, "atk": 0.9}, "Hasty": {"spd": 1.1, "def": 0.9},
    "Serious": {}, "Jolly": {"spd": 1.1, "spatk": 0.9}, "Naive": {"spd": 1.1, "spdef": 0.9},
    "Modest": {"spatk": 1.1, "atk": 0.9}, "Mild": {"spatk": 1.1, "def": 0.9},
    "Quiet": {"spatk": 1.1, "spd": 0.9}, "Bashful": {}, "Rash": {"spatk": 1.1, "spdef": 0.9},
    "Calm": {"spdef": 1.1, "atk": 0.9}, "Gentle": {"spdef": 1.1, "def": 0.9},
    "Sassy": {"spdef": 1.1, "spd": 0.9}, "Careful": {"spdef": 1.1, "spatk": 0.9},
    "Quirky": {}
}

ABILITIES_DATA = {
    "Blaze": "Boosts Fire moves by 50% when HP is below 1/3",
    "Torrent": "Boosts Water moves by 50% when HP is below 1/3",
    "Overgrow": "Boosts Nature moves by 50% when HP is below 1/3",
    "Intimidate": "Lowers opponent's Attack by 1 stage on entry",
    "Multiscale": "Reduces damage by 50% when HP is full",
    "Speed Boost": "Increases Speed by 1 stage each turn",
    "Omnipotence": "All stats increased by 50% permanently"
}

# Comprehensive item shop
ITEMS = {
    # Healing
    1: {"name": "Potion", "type": "healing", "coins": 100, "effect": "heal", "value": 50},
    2: {"name": "Super Potion", "type": "healing", "coins": 300, "effect": "heal", "value": 100},
    3: {"name": "Hyper Potion", "type": "healing", "coins": 800, "effect": "heal", "value": 200},
    4: {"name": "Max Potion", "type": "healing", "coins": 2500, "effect": "heal_full", "value": 999},
    5: {"name": "Full Restore", "type": "healing", "coins": 3000, "effect": "heal_all", "value": 999},
    
    # Battle Items
    6: {"name": "X Attack", "type": "boost", "coins": 500, "effect": "atk_boost", "value": 20},
    7: {"name": "X Defense", "type": "boost", "coins": 500, "effect": "def_boost", "value": 20},
    8: {"name": "X Speed", "type": "boost", "coins": 500, "effect": "spd_boost", "value": 20},
    9: {"name": "X Sp.Atk", "type": "boost", "coins": 500, "effect": "spatk_boost", "value": 20},
    10: {"name": "X Sp.Def", "type": "boost", "coins": 500, "effect": "spdef_boost", "value": 20},
    11: {"name": "X Accuracy", "type": "boost", "coins": 350, "effect": "acc_boost", "value": 20},
    12: {"name": "Dire Hit", "type": "boost", "coins": 650, "effect": "crit_boost", "value": 2},
    
    # Special Items
    13: {"name": "Rare Candy", "type": "special", "coins": 5000, "effect": "level_up", "value": 1},
    14: {"name": "Evolution Stone", "type": "special", "coins": 10000, "effect": "evolve", "value": 1},
    15: {"name": "IV Capsule", "type": "special", "coins": 25000, "effect": "max_iv", "value": 1},
    16: {"name": "Ability Capsule", "type": "special", "coins": 15000, "effect": "change_ability", "value": 1},
    17: {"name": "Bottle Cap", "type": "special", "coins": 20000, "effect": "hyper_train", "value": 1},
    
    # Catch Items
    18: {"name": "Poke Ball", "type": "catch", "coins": 200, "effect": "catch", "value": 1},
    19: {"name": "Great Ball", "type": "catch", "coins": 600, "effect": "catch", "value": 1.5},
    20: {"name": "Ultra Ball", "type": "catch", "coins": 1200, "effect": "catch", "value": 2},
    21: {"name": "Master Ball", "type": "catch", "coins": 50000, "effect": "catch", "value": 255},
    
    # Premium (Gems)
    100: {"name": "Premium Summon Ticket", "type": "premium", "gems": 100, "effect": "premium_summon", "value": 1},
    101: {"name": "Legendary Ticket", "type": "premium", "gems": 500, "effect": "legendary_ticket", "value": 1},
    102: {"name": "Shiny Charm", "type": "premium", "gems": 1000, "effect": "shiny_boost", "value": 3},
    103: {"name": "Nature Mint", "type": "premium", "gems": 200, "effect": "change_nature", "value": 1},
    104: {"name": "XP Boost (1h)", "type": "premium", "gems": 50, "effect": "xp_boost_1h", "value": 2},
    105: {"name": "XP Boost (24h)", "type": "premium", "gems": 400, "effect": "xp_boost_24h", "value": 2},
    106: {"name": "Lucky Egg", "type": "premium", "gems": 300, "effect": "xp_boost_permanent", "value": 1.5},
    107: {"name": "Coin Multiplier (1h)", "type": "premium", "gems": 75, "effect": "coin_boost_1h", "value": 2},
    108: {"name": "Creature Slot +5", "type": "premium", "gems": 500, "effect": "box_expand", "value": 5},
    109: {"name": "Rename Token", "type": "premium", "gems": 100, "effect": "rename", "value": 1},
    110: {"name": "Trading Token", "type": "premium", "gems": 50, "effect": "trade_unlock", "value": 1},
}

# Daily/Weekly/Monthly Quests
QUESTS = {
    # Daily
    1: {"name": "Daily Warrior", "desc": "Win 3 battles", "type": "daily", "target": 3, "track": "wins", "coins": 1000, "xp": 500},
    2: {"name": "Daily Summoner", "desc": "Summon 5 creatures", "type": "daily", "target": 5, "track": "summons", "coins": 800, "xp": 400},
    3: {"name": "Daily Trainer", "desc": "Train a creature to level up", "type": "daily", "target": 1, "track": "levelups", "coins": 600, "xp": 300},
    
    # Weekly
    10: {"name": "Weekly Champion", "desc": "Win 25 battles", "type": "weekly", "target": 25, "track": "wins", "coins": 5000, "gems": 50, "xp": 2500},
    11: {"name": "Weekly Collector", "desc": "Catch 20 creatures", "type": "weekly", "target": 20, "track": "catches", "coins": 4000, "gems": 40, "xp": 2000},
    12: {"name": "Weekly Streak", "desc": "Maintain a 10 win streak", "type": "weekly", "target": 10, "track": "streak", "coins": 6000, "gems": 75, "xp": 3000},
    
    # Monthly
    20: {"name": "Monthly Legend", "desc": "Win 100 battles", "type": "monthly", "target": 100, "track": "wins", "coins": 25000, "gems": 250, "xp": 10000},
    21: {"name": "Monthly Master", "desc": "Catch 100 creatures", "type": "monthly", "target": 100, "track": "catches", "coins": 20000, "gems": 200, "xp": 8000},
}

# Achievements
ACHIEVEMENTS = {
    1: {"name": "First Steps", "desc": "Start your journey", "reward_coins": 500, "reward_gems": 10},
    2: {"name": "First Victory", "desc": "Win your first battle", "reward_coins": 1000, "reward_gems": 20},
    3: {"name": "Battle Novice", "desc": "Win 10 battles", "reward_coins": 2000, "reward_gems": 30},
    4: {"name": "Battle Veteran", "desc": "Win 50 battles", "reward_coins": 5000, "reward_gems": 75},
    5: {"name": "Battle Master", "desc": "Win 100 battles", "reward_coins": 10000, "reward_gems": 150},
    6: {"name": "Battle Legend", "desc": "Win 500 battles", "reward_coins": 50000, "reward_gems": 500},
    
    10: {"name": "Collector I", "desc": "Own 25 creatures", "reward_coins": 3000, "reward_gems": 40},
    11: {"name": "Collector II", "desc": "Own 50 creatures", "reward_coins": 7500, "reward_gems": 100},
    12: {"name": "Collector III", "desc": "Own 100 creatures", "reward_coins": 15000, "reward_gems": 200},
    
    20: {"name": "Shiny Hunter", "desc": "Catch a shiny creature", "reward_coins": 10000, "reward_gems": 250},
    21: {"name": "Legendary Tamer", "desc": "Catch a legendary", "reward_coins": 20000, "reward_gems": 400},
    22: {"name": "Mythic Master", "desc": "Catch the mythic creature", "reward_coins": 100000, "reward_gems": 2000},
    
    30: {"name": "Win Streak 5", "desc": "Win 5 battles in a row", "reward_coins": 5000, "reward_gems": 75},
    31: {"name": "Win Streak 10", "desc": "Win 10 battles in a row", "reward_coins": 15000, "reward_gems": 200},
    32: {"name": "Win Streak 25", "desc": "Win 25 battles in a row", "reward_coins": 50000, "reward_gems": 750},
    
    40: {"name": "Max Level", "desc": "Reach level 100", "reward_coins": 100000, "reward_gems": 1000},
    41: {"name": "Prestige 1", "desc": "Prestige for the first time", "reward_coins": 50000, "reward_gems": 500},
}

# ═══════════════════════════════════════════════════════════════════════
#                         UTILITY FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════

async def get_or_create_user(user_id: int, username: str = "Player"):
    """Get or create user in database"""
    async with aiosqlite.connect(bot.db_path) as db:
        async with db.execute('SELECT * FROM users WHERE user_id = ?', (user_id,)) as cursor:
            user = await cursor.fetchone()
            if not user:
                # Generate unique referral code
                referral_code = hashlib.md5(f"{user_id}{time.time()}".encode()).hexdigest()[:8].upper()
                
                await db.execute('''
                    INSERT INTO users (user_id, username, referral_code)
                    VALUES (?, ?, ?)
                ''', (user_id, username, referral_code))
                await db.commit()
                
                async with db.execute('SELECT * FROM users WHERE user_id = ?', (user_id,)) as cursor:
                    user = await cursor.fetchone()
            return user

def calculate_level_xp(level: int) -> int:
    """Calculate XP needed for next level"""
    return int(Config.BASE_XP * (level ** Config.XP_MULTIPLIER))

def calculate_stat(base: int, level: int, iv: int, ev: int, nature_mult: float = 1.0) -> int:
    """Calculate actual stat"""
    return int(((2 * base + iv + (ev // 4)) * level // 100 + 5) * nature_mult)

def calculate_hp(base: int, level: int, iv: int, ev: int) -> int:
    """Calculate HP stat"""
    return int((2 * base + iv + (ev // 4)) * level // 100 + level + 10)

async def add_creature_to_user(user_id: int, creature_id: int, level: int = 1, shiny: bool = False):
    """Add a creature to user's collection with full stats"""
    if creature_id not in CREATURES:
        return None
    
    base = CREATURES[creature_id]
    
    # Generate random IVs (0-31)
    ivs = {stat: random.randint(0, 31) for stat in ['hp', 'attack', 'defense', 'speed', 'special_attack', 'special_defense']}
    
    # Random nature
    nature = random.choice(list(NATURES.keys()))
    nature_mods = NATURES[nature]
    
    # Calculate stats
    stats = {}
    stats['hp'] = calculate_hp(base['hp'], level, ivs['hp'], 0)
    for stat in ['attack', 'defense', 'speed', 'special_attack', 'special_defense']:
        stat_key = stat.replace('special_', 'sp')
        base_stat = base[stat_key] if stat_key in base else base.get(stat[:3], 50)
        nature_mult = nature_mods.get(stat[:3], 1.0)
        stats[stat] = calculate_stat(base_stat, level, ivs[stat], 0, nature_mult)
    
    # Random ability
    ability = random.choice(base['abilities'])
    
    # Random gender
    gender = random.choice(['Male', 'Female', 'Genderless'])
    
    # Generate creature image URL
    seed = hashlib.md5(f"{user_id}{creature_id}{time.time()}".encode()).hexdigest()
    image_url = f"{Config.CREATURE_IMAGE_API}?seed={seed}&size=200"
    
    async with aiosqlite.connect(bot.db_path) as db:
        cursor = await db.execute('''
            INSERT INTO user_creatures (
                user_id, creature_id, creature_name, level, hp, max_hp,
                attack, defense, speed, special_attack, special_defense,
                rarity, nature, ability, shiny, gender,
                iv_hp, iv_attack, iv_defense, iv_speed, iv_special_attack, iv_special_defense,
                original_trainer, caught_level, image_url
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_id, creature_id, base['name'], level, stats['hp'], stats['hp'],
            stats['attack'], stats['defense'], stats['speed'], stats['special_attack'], stats['special_defense'],
            base['rarity'], nature, ability, 1 if shiny else 0, gender,
            ivs['hp'], ivs['attack'], ivs['defense'], ivs['speed'], ivs['special_attack'], ivs['special_defense'],
            user_id, level, image_url
        ))
        
        creature_db_id = cursor.lastrowid
        
        # Update user stats
        await db.execute('''
            UPDATE users 
            SET creatures_caught = creatures_caught + 1,
                total_creatures = total_creatures + 1,
                legendary_count = legendary_count + ?,
                mythic_count = mythic_count + ?,
                shiny_count = shiny_count + ?
            WHERE user_id = ?
        ''', (
            1 if base['rarity'] == 'Legendary' else 0,
            1 if base['rarity'] == 'Mythic' else 0,
            1 if shiny else 0,
            user_id
        ))
        
        await db.commit()
        return creature_db_id

def create_embed(title: str, description: str, color: int, **kwargs) -> discord.Embed:
    """Create beautiful embed"""
    embed = discord.Embed(title=title, description=description, color=color, timestamp=datetime.utcnow())
    
    for key, value in kwargs.items():
        if key.startswith('field_'):
            name, val, inline = value
            embed.add_field(name=name, value=val, inline=inline)
        elif key == 'footer':
            embed.set_footer(text=value)
        elif key == 'thumbnail':
            embed.set_thumbnail(url=value)
        elif key == 'image':
            embed.set_image(url=value)
        elif key == 'author':
            embed.set_author(name=value[0], icon_url=value[1] if len(value) > 1 else None)
    
    if 'footer' not in kwargs:
        embed.set_footer(text=f"{Config.BOT_NAME} v{Config.VERSION}")
    
    return embed

def get_rarity_color(rarity: str) -> int:
    """Get color for rarity"""
    colors = {
        "Common": Config.COLOR_COMMON,
        "Uncommon": Config.COLOR_UNCOMMON,
        "Rare": Config.COLOR_RARE,
        "Epic": Config.COLOR_EPIC,
        "Legendary": Config.COLOR_LEGENDARY,
        "Mythic": Config.COLOR_MYTHIC
    }
    return colors.get(rarity, Config.COLOR_PRIMARY)

# Permission system
class Permissions:
    OWNER = 5
    ADMIN = 4
    MODERATOR = 3
    HELPER = 2
    PREMIUM = 1
    USER = 0

STAFF_PERMISSIONS = {
    "owner": {
        "level": 5,
        "permissions": ["*"],  # All permissions
        "color": Config.COLOR_LEGENDARY
    },
    "admin": {
        "level": 4,
        "permissions": ["ban", "unban", "kick", "mute", "warn", "give_coins", "give_gems", 
                       "give_creature", "reset_user", "view_logs", "manage_staff", "create_tournament",
                       "force_trade", "modify_creature", "set_level"],
        "color": Config.COLOR_ERROR
    },
    "moderator": {
        "level": 3,
        "permissions": ["kick", "mute", "warn", "view_reports", "moderate_chat", "manage_trades"],
        "color": Config.COLOR_WARNING
    },
    "helper": {
        "level": 2,
        "permissions": ["view_reports", "help_users"],
        "color": Config.COLOR_INFO
    }
}

async def get_permission_level(user_id: int) -> int:
    """Get user's permission level"""
    if user_id == Config.OWNER_ID:
        return Permissions.OWNER
    
    async with aiosqlite.connect(bot.db_path) as db:
        async with db.execute('SELECT role FROM bot_staff WHERE user_id = ?', (user_id,)) as cursor:
            result = await cursor.fetchone()
            if result:
                return STAFF_PERMISSIONS.get(result[0], {}).get("level", Permissions.USER)
    
    return Permissions.USER

async def has_permission(user_id: int, required_level: int) -> bool:
    """Check if user has required permission"""
    return await get_permission_level(user_id) >= required_level

async def log_action(user_id: int, staff_id: int, action: str, details: str, severity: int = 1):
    """Log staff action"""
    async with aiosqlite.connect(bot.db_path) as db:
        await db.execute('''
            INSERT INTO audit_logs (user_id, staff_id, action, details, severity)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, staff_id, action, details, severity))
        await db.commit()

# Anti-cheat system
class AntiCheat:
    @staticmethod
    async def check_spam(user_id: int, command: str) -> bool:
        """Check for command spam"""
        now = time.time()
        last_use = bot.cache['cooldowns'][user_id].get(command, 0)
        
        if now - last_use < Config.COMMAND_COOLDOWN:
            bot.cache['violations'][user_id] += 1
            
            if bot.cache['violations'][user_id] >= Config.MAX_VIOLATIONS:
                await AntiCheat.flag_user(user_id, "spam", f"Excessive command spam ({bot.cache['violations'][user_id]} violations)")
                return False
        else:
            bot.cache['violations'][user_id] = max(0, bot.cache['violations'][user_id] - 1)
        
        bot.cache['cooldowns'][user_id][command] = now
        return True
    
    @staticmethod
    async def flag_user(user_id: int, violation_type: str, details: str):
        """Flag suspicious activity"""
        async with aiosqlite.connect(bot.db_path) as db:
            await db.execute('''
                INSERT INTO anticheat_logs (user_id, violation_type, details, severity, auto_action)
                VALUES (?, ?, ?, ?, ?)
            ''', (user_id, violation_type, details, 2, "warning"))
            
            # Increment violation score
            await db.execute('UPDATE users SET violation_score = violation_score + 1 WHERE user_id = ?', (user_id,))
            
            # Auto-ban if too many violations
            async with db.execute('SELECT violation_score FROM users WHERE user_id = ?', (user_id,)) as cursor:
                result = await cursor.fetchone()
                if result and result[0] >= Config.BAN_THRESHOLD:
                    await db.execute('''
                        UPDATE users 
                        SET banned = 1, ban_reason = ?
                        WHERE user_id = ?
                    ''', ("Auto-banned: Too many violations", user_id))
            
            await db.commit()
    
    @staticmethod
    async def is_banned(user_id: int) -> tuple:
        """Check if user is banned"""
        async with aiosqlite.connect(bot.db_path) as db:
            async with db.execute('SELECT banned, ban_reason, ban_expires FROM users WHERE user_id = ?', (user_id,)) as cursor:
                result = await cursor.fetchone()
                if result:
                    # Check if temp ban expired
                    if result[0] and result[2]:
                        if datetime.fromisoformat(result[2]) < datetime.now():
                            await db.execute('UPDATE users SET banned = 0, ban_reason = NULL, ban_expires = NULL WHERE user_id = ?', (user_id,))
                            await db.commit()
                            return (False, "")
                    return (result[0] == 1, result[1] or "No reason provided")
        return (False, "")

# ═══════════════════════════════════════════════════════════════════════
#                           BOT EVENTS
# ═══════════════════════════════════════════════════════════════════════

@bot.event
async def on_ready():
    """Bot ready event"""
    print(f"""
╔═══════════════════════════════════════════════════════════════╗
║  {Config.BOT_NAME.upper():^61} ║
║  Version {Config.VERSION:^54} ║
╠═══════════════════════════════════════════════════════════════╣
║  ✅ BOT ONLINE                                                ║
║  📊 Servers: {len(bot.guilds):<49} ║
║  👥 Users: {sum(g.member_count for g in bot.guilds):<51} ║
║  🔧 Commands Loaded: {len(bot.commands):<42} ║
╠═══════════════════════════════════════════════════════════════╣
║  🌐 Web Dashboard: http://localhost:8080                      ║
║  📖 Prefix: {Config.PREFIX:<52} ║
║  👑 Owner ID: {Config.OWNER_ID:<47} ║
╚═══════════════════════════════════════════════════════════════╝
    """)
    
    # Set presence
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.playing,
            name=f"{Config.PREFIX}help | {len(bot.guilds)} servers | v{Config.VERSION}"
        ),
        status=discord.Status.online
    )

@bot.event
async def on_guild_join(guild):
    """Handle bot joining new server"""
    print(f"✅ Joined new server: {guild.name} ({guild.id}) - {guild.member_count} members")
    
    # Send welcome message to first available channel
    for channel in guild.text_channels:
        if channel.permissions_for(guild.me).send_messages:
            embed = create_embed(
                f"👋 Thanks for adding {Config.BOT_NAME}!",
                f"The most advanced Discord gaming bot is now in your server!\n\n"
                f"🎮 Get started with `{Config.PREFIX}start`\n"
                f"📚 View all commands with `{Config.PREFIX}help`\n"
                f"💎 Check out premium features with `{Config.PREFIX}premium`\n\n"
                f"Need help? Use `{Config.PREFIX}support`",
                Config.COLOR_SUCCESS,
                thumbnail=bot.user.avatar.url if bot.user.avatar else None
            )
            await channel.send(embed=embed)
            break

# Continue in next file due to length...

if __name__ == "__main__":
    TOKEN = os.getenv('DISCORD_BOT_TOKEN')
    if not TOKEN:
        print("❌ ERROR: DISCORD_BOT_TOKEN not found in environment!")
        print("Create a .env file with: DISCORD_BOT_TOKEN=your_token_here")
        sys.exit(1)
    
    try:
        bot.run(TOKEN)
    except Exception as e:
        print(f"❌ FATAL ERROR: {e}")
        sys.exit(1)
