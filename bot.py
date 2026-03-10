"""
NEXUS LEGENDS ULTIMATE - COMPLETE BOT
All commands included - no external files needed
"""

import discord
from discord.ext import commands, tasks
from discord.ui import Button, View
import aiosqlite
import asyncio
import random
import os
import sys
from datetime import datetime, timedelta
from collections import defaultdict

# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
#                           CONFIGURATION
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

class Config:
    OWNER_ID = int(os.getenv('BOT_OWNER_ID', 123456789012345678))
    PREFIX = "nx!"
    BOT_NAME = "Nexus Legends Ultimate"
    VERSION = "3.0.0"
    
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
    
    EMOJI = {
        'coin': 'ðŸ’Ž', 'gem': 'ðŸ’ ', 'xp': 'â­', 'level': 'ðŸ”°',
        'crown': 'ðŸ‘‘', 'fire': 'ðŸ”¥', 'sword': 'âš”ï¸', 'shield': 'ðŸ›¡ï¸',
        'speed': 'âš¡', 'hp': 'â¤ï¸', 'shiny': 'âœ¨', 'battle': 'âš”ï¸'
    }
    
    STARTER_COINS = 10000
    STARTER_GEMS = 100
    DAILY_COINS = (1000, 3000)
    DAILY_GEMS = (10, 50)
    SUMMON_COST = 100
    BATTLE_COOLDOWN = 30

# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
#                           GAME DATA
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

CREATURES = {
    1: {"name": "Pyrixferno", "type": "Fire", "type2": "Dragon", "hp": 55, "atk": 65, "def": 50, "spd": 75, "spatk": 70, "spdef": 55, "rarity": "Common"},
    2: {"name": "Aquastorm", "type": "Water", "type2": "Ice", "hp": 60, "atk": 55, "def": 60, "spd": 65, "spatk": 75, "spdef": 70, "rarity": "Common"},
    3: {"name": "Terravolt", "type": "Earth", "type2": "Electric", "hp": 70, "atk": 60, "def": 70, "spd": 50, "spatk": 60, "spdef": 65, "rarity": "Common"},
    4: {"name": "Voltstriker", "type": "Electric", "type2": "Steel", "hp": 50, "atk": 80, "def": 60, "spd": 100, "spatk": 85, "spdef": 65, "rarity": "Uncommon"},
    5: {"name": "Glacierfang", "type": "Ice", "type2": "Dark", "hp": 65, "atk": 75, "def": 70, "spd": 80, "spatk": 80, "spdef": 75, "rarity": "Uncommon"},
    6: {"name": "Shadowreaper", "type": "Dark", "type2": "Ghost", "hp": 75, "atk": 105, "def": 70, "spd": 100, "spatk": 90, "spdef": 75, "rarity": "Rare"},
    7: {"name": "Luminael", "type": "Light", "type2": "Psychic", "hp": 85, "atk": 80, "def": 80, "spd": 95, "spatk": 120, "spdef": 100, "rarity": "Rare"},
    8: {"name": "Draconis Rex", "type": "Dragon", "type2": "Fire", "hp": 100, "atk": 130, "def": 95, "spd": 110, "spatk": 125, "spdef": 100, "rarity": "Epic"},
    9: {"name": "Titanforge", "type": "Steel", "type2": "Rock", "hp": 120, "atk": 140, "def": 150, "spd": 60, "spatk": 90, "spdef": 120, "rarity": "Epic"},
    14: {"name": "Celestara", "type": "Cosmic", "type2": "Fairy", "hp": 125, "atk": 135, "def": 115, "spd": 125, "spatk": 155, "spdef": 130, "rarity": "Legendary"},
    15: {"name": "Voidreaver", "type": "Void", "type2": "Ghost", "hp": 120, "atk": 160, "def": 105, "spd": 140, "spatk": 145, "spdef": 110, "rarity": "Legendary"},
    16: {"name": "Chronostrike", "type": "Time", "type2": "Psychic", "hp": 130, "atk": 145, "def": 120, "spd": 150, "spatk": 140, "spdef": 125, "rarity": "Legendary"},
    99: {"name": "OMNIGOD PRIME", "type": "Omni", "type2": "Divine", "hp": 200, "atk": 200, "def": 180, "spd": 180, "spatk": 220, "spdef": 200, "rarity": "Mythic"},
}

RARITY_RATES = {
    "Common": 50,
    "Uncommon": 30,
    "Rare": 15,
    "Epic": 4,
    "Legendary": 0.99,
    "Mythic": 0.01
}

SHINY_RATE = 1/4096

NATURES = ["Hardy", "Lonely", "Brave", "Adamant", "Naughty", "Bold", "Docile", "Relaxed", "Impish", "Lax", "Timid", "Hasty", "Serious", "Jolly", "Naive", "Modest", "Mild", "Quiet", "Bashful", "Rash", "Calm", "Gentle", "Sassy", "Careful", "Quirky"]

ITEMS = {
    1: {"name": "Potion", "type": "healing", "coins": 100, "effect": "heal", "value": 50},
    2: {"name": "Super Potion", "type": "healing", "coins": 300, "effect": "heal", "value": 100},
    3: {"name": "Hyper Potion", "type": "healing", "coins": 800, "effect": "heal", "value": 200},
    4: {"name": "Max Potion", "type": "healing", "coins": 2500, "effect": "heal_full", "value": 999},
    13: {"name": "Rare Candy", "type": "special", "coins": 5000, "effect": "level_up", "value": 1},
    14: {"name": "Evolution Stone", "type": "special", "coins": 10000, "effect": "evolve", "value": 1},
    100: {"name": "Premium Ticket", "type": "premium", "gems": 100, "effect": "premium_summon", "value": 1},
    101: {"name": "Legendary Ticket", "type": "premium", "gems": 500, "effect": "legendary_ticket", "value": 1},
    102: {"name": "Shiny Charm", "type": "premium", "gems": 1000, "effect": "shiny_boost", "value": 3},
}

# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
#                           BOT SETUP
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

intents = discord.Intents.all()
bot = commands.Bot(command_prefix=Config.PREFIX, intents=intents, help_command=None, case_insensitive=True)

# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
#                       DATABASE FUNCTIONS
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

async def init_database():
    async with aiosqlite.connect('nexus_ultimate.db') as db:
        await db.execute('PRAGMA journal_mode=WAL')
        
        await db.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                coins INTEGER DEFAULT 10000,
                gems INTEGER DEFAULT 100,
                xp INTEGER DEFAULT 0,
                level INTEGER DEFAULT 1,
                prestige INTEGER DEFAULT 0,
                wins INTEGER DEFAULT 0,
                losses INTEGER DEFAULT 0,
                draws INTEGER DEFAULT 0,
                total_battles INTEGER DEFAULT 0,
                win_streak INTEGER DEFAULT 0,
                best_streak INTEGER DEFAULT 0,
                creatures_caught INTEGER DEFAULT 0,
                legendary_count INTEGER DEFAULT 0,
                mythic_count INTEGER DEFAULT 0,
                shiny_count INTEGER DEFAULT 0,
                total_creatures INTEGER DEFAULT 0,
                premium INTEGER DEFAULT 0,
                premium_tier INTEGER DEFAULT 0,
                banned INTEGER DEFAULT 0,
                ban_reason TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_seen TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_daily TIMESTAMP,
                last_battle TIMESTAMP,
                last_summon TIMESTAMP
            )
        ''')
        
        await db.execute('''
            CREATE TABLE IF NOT EXISTS user_creatures (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                creature_id INTEGER,
                creature_name TEXT,
                custom_name TEXT,
                level INTEGER DEFAULT 1,
                xp INTEGER DEFAULT 0,
                hp INTEGER,
                max_hp INTEGER,
                attack INTEGER,
                defense INTEGER,
                speed INTEGER,
                special_attack INTEGER,
                special_defense INTEGER,
                rarity TEXT,
                nature TEXT,
                shiny INTEGER DEFAULT 0,
                gender TEXT,
                iv_hp INTEGER,
                iv_attack INTEGER,
                iv_defense INTEGER,
                iv_speed INTEGER,
                total_battles INTEGER DEFAULT 0,
                battle_wins INTEGER DEFAULT 0,
                battle_losses INTEGER DEFAULT 0,
                is_favorite INTEGER DEFAULT 0,
                caught_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        await db.execute('''
            CREATE TABLE IF NOT EXISTS inventory (
                user_id INTEGER,
                item_id INTEGER,
                quantity INTEGER DEFAULT 1,
                PRIMARY KEY (user_id, item_id)
            )
        ''')
        
        await db.execute('''
            CREATE TABLE IF NOT EXISTS bot_staff (
                user_id INTEGER PRIMARY KEY,
                role TEXT,
                permissions TEXT DEFAULT '[]',
                appointed_by INTEGER,
                appointed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        await db.commit()
        print("âœ… Database initialized!")

async def get_or_create_user(user_id: int, username: str = "Player"):
    async with aiosqlite.connect('nexus_ultimate.db') as db:
        async with db.execute('SELECT * FROM users WHERE user_id = ?', (user_id,)) as cursor:
            user = await cursor.fetchone()
            if not user:
                await db.execute('INSERT INTO users (user_id, username) VALUES (?, ?)', (user_id, username))
                await db.commit()
                async with db.execute('SELECT * FROM users WHERE user_id = ?', (user_id,)) as cursor:
                    user = await cursor.fetchone()
            return user

async def add_creature_to_user(user_id: int, creature_id: int, level: int = 1, shiny: bool = False):
    if creature_id not in CREATURES:
        creature_id = 1
    
    base = CREATURES[creature_id]
    nature = random.choice(NATURES)
    gender = random.choice(['Male', 'Female', 'Genderless'])
    
    # Generate IVs
    ivs = {
        'hp': random.randint(0, 31),
        'attack': random.randint(0, 31),
        'defense': random.randint(0, 31),
        'speed': random.randint(0, 31)
    }
    
    # Calculate stats
    hp = base['hp'] + ivs['hp'] + (level * 2)
    attack = base['atk'] + ivs['attack'] + level
    defense = base['def'] + ivs['defense'] + level
    speed = base['spd'] + ivs['speed'] + level
    special_attack = base.get('spatk', 50) + level
    special_defense = base.get('spdef', 50) + level
    
    async with aiosqlite.connect('nexus_ultimate.db') as db:
        cursor = await db.execute('''
            INSERT INTO user_creatures (
                user_id, creature_id, creature_name, level, hp, max_hp,
                attack, defense, speed, special_attack, special_defense,
                rarity, nature, shiny, gender,
                iv_hp, iv_attack, iv_defense, iv_speed
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_id, creature_id, base['name'], level, hp, hp,
            attack, defense, speed, special_attack, special_defense,
            base['rarity'], nature, 1 if shiny else 0, gender,
            ivs['hp'], ivs['attack'], ivs['defense'], ivs['speed']
        ))
        
        creature_db_id = cursor.lastrowid
        
        # Update user stats
        await db.execute('''
            UPDATE users SET 
                creatures_caught = creatures_caught + 1,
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

def create_embed(title: str, description: str, color: int) -> discord.Embed:
    embed = discord.Embed(title=title, description=description, color=color, timestamp=datetime.utcnow())
    embed.set_footer(text=f"{Config.BOT_NAME} v{Config.VERSION}")
    return embed

def get_rarity_color(rarity: str) -> int:
    colors = {
        "Common": Config.COLOR_COMMON,
        "Uncommon": Config.COLOR_UNCOMMON,
        "Rare": Config.COLOR_RARE,
        "Epic": Config.COLOR_EPIC,
        "Legendary": Config.COLOR_LEGENDARY,
        "Mythic": Config.COLOR_MYTHIC
    }
    return colors.get(rarity, Config.COLOR_PRIMARY)

# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
#                           BOT EVENTS
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

@bot.event
async def on_ready():
    await init_database()
    print(f"""
â•”â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•—
â•‘  {Config.BOT_NAME.upper():^61} â•‘
â•‘  Version {Config.VERSION:^54} â•‘
â• â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•£
â•‘  âœ… BOT ONLINE                                                â•‘
â•‘  ðŸ“Š Servers: {len(bot.guilds):<49} â•‘
â•‘  ðŸ‘¥ Users: {sum(g.member_count for g in bot.guilds):<51} â•‘
â•‘  ðŸ”§ Commands: {len(bot.commands):<46} â•‘
â• â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•£
â•‘  ðŸ“– Prefix: {Config.PREFIX:<52} â•‘
â•‘  ðŸ‘‘ Owner ID: {Config.OWNER_ID:<47} â•‘
â•šâ•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
    """)
    await bot.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.playing,
            name=f"{Config.PREFIX}help | {len(bot.guilds)} servers"
        )
    )

# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•
#                        CORE COMMANDS
# â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•â•

@bot.command(name='setowner', hidden=True)
async def setowner_cmd(ctx):
    """One-time owner setup"""
    async with aiosqlite.connect('nexus_ultimate.db') as db:
        async with db.execute('SELECT COUNT(*) FROM bot_staff WHERE role = ?', ('owner',)) as cursor:
            if (await cursor.fetchone())[0] > 0:
                await ctx.send("âŒ Owner already set!")
                return
        
        await db.execute('''
            INSERT INTO bot_staff (user_id, role, permissions, appointed_by)
            VALUES (?, ?, ?, ?)
        ''', (ctx.author.id, 'owner', '["*"]', ctx.author.id))
        await db.commit()
    
    embed = create_embed(
        f"{Config.EMOJI['crown']} OWNER SET!",
        f"{ctx.author.mention} is now the **ULTIMATE OWNER**!\n\n"
        f"âœ… Full bot control granted\n"
        f"âœ… All permissions unlocked\n\n"
        f"**Next:** Update bot.py line 23:\n"
        f"`OWNER_ID = {ctx.author.id}`",
        Config.COLOR_LEGENDARY
    )
    await ctx.send(embed=embed)

@bot.command(name='start', aliases=['begin'])
async def start_cmd(ctx):
    """Begin your journey!"""
    user = await get_or_create_user(ctx.author.id, ctx.author.name)
    
    async with aiosqlite.connect('nexus_ultimate.db') as db:
        async with db.execute('SELECT COUNT(*) FROM user_creatures WHERE user_id = ?', (ctx.author.id,)) as cursor:
            count = (await cursor.fetchone())[0]
            if count > 0:
                await ctx.send(embed=create_embed(
                    "âš ï¸ Already Started!",
                    f"You've already begun your journey!\nUse `{Config.PREFIX}profile` to see your progress.",
                    Config.COLOR_WARNING
                ))
                return
    
    embed = create_embed(
        f"ðŸŒŸ Welcome to {Config.BOT_NAME}!",
        "Choose your starter creature!\n\nReact to choose:",
        Config.COLOR_PRIMARY
    )
    
    for i, cid in enumerate([1, 2, 3], 1):
        c = CREATURES[cid]
        embed.add_field(
            name=f"{i}ï¸âƒ£ {c['name']} - {c['type']}/{c['type2']}",
            value=f"{Config.EMOJI['hp']} HP: {c['hp']} | {Config.EMOJI['sword']} ATK: {c['atk']}\n{Config.EMOJI['shield']} DEF: {c['def']} | {Config.EMOJI['speed']} SPD: {c['spd']}",
            inline=False
        )
    
    msg = await ctx.send(embed=embed)
    for emoji in ['1ï¸âƒ£', '2ï¸âƒ£', '3ï¸âƒ£']:
        await msg.add_reaction(emoji)
    
    def check(r, u):
        return u == ctx.author and str(r.emoji) in ['1ï¸âƒ£', '2ï¸âƒ£', '3ï¸âƒ£'] and r.message.id == msg.id
    
    try:
        reaction, user = await bot.wait_for('reaction_add', timeout=60, check=check)
        choice = ['1ï¸âƒ£', '2ï¸âƒ£', '3ï¸âƒ£'].index(str(reaction.emoji)) + 1
        
        creature_id = await add_creature_to_user(ctx.author.id, choice, level=5)
        creature = CREATURES[choice]
        
        success_embed = create_embed(
            "ðŸŽ‰ CONGRATULATIONS!",
            f"You chose **{creature['name']}**!\n\n"
            f"Type: {creature['type']}/{creature['type2']}\n"
            f"Starting Level: 5\n\n"
            f"**Starter Bonus:**\n"
            f"{Config.EMOJI['coin']} 10,000 Coins\n"
            f"{Config.EMOJI['gem']} 100 Gems\n\n"
            f"Use `{Config.PREFIX}collection` to view!\n"
            f"Use `{Config.PREFIX}help` for commands!",
            get_rarity_color(creature['rarity'])
        )
        
        await ctx.send(embed=success_embed)
        
    except asyncio.TimeoutError:
        await ctx.send("â° Starter selection timed out!")

@bot.command(name='help', aliases=['h', 'commands'])
async def help_cmd(ctx):
    """Get help with commands"""
    embed = create_embed(
        f"ðŸ“š {Config.BOT_NAME} - Command Center",
        f"The most advanced Discord gaming bot!\nPrefix: `{Config.PREFIX}`",
        Config.COLOR_INFO
    )
    
    embed.add_field(
        name="ðŸŽ® Core Commands",
        value=f"`start` `profile` `daily` `summon` `collection` `info`",
        inline=False
    )
    
    embed.add_field(
        name=f"{Config.EMOJI['battle']} Battle",
        value=f"`battle @user` `duel @user`",
        inline=False
    )
    
    embed.add_field(
        name=f"{Config.EMOJI['coin']} Economy",
        value=f"`shop` `buy <id>` `inventory`",
        inline=False
    )
    
    embed.add_field(
        name="ðŸ‘‘ Owner Commands",
        valu
