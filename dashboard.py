"""
WEB DASHBOARD FOR NEXUS LEGENDS ULTIMATE
Access at: http://localhost:8080 (or your server IP)

Features:
- Real-time bot statistics
- User management
- Database viewer
- Command logs
- Staff management
- Economy controls
"""

from flask import Flask, render_template_string, request, jsonify, session, redirect, url_for
from flask_cors import CORS
import aiosqlite
import asyncio
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = os.getenv('WEB_DASHBOARD_SECRET', 'change-this-secret-key-in-production')
CORS(app)

DB_PATH = 'nexus_ultimate.db'
OWNER_ID = 123456789012345678  # Same as in bot.py

# Simple authentication
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
@login_required
def dashboard():
    return render_template_string(DASHBOARD_HTML)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Simple password check (change this!)
        password = request.form.get('password')
        if password == os.getenv('DASHBOARD_PASSWORD', 'admin123'):
            session['logged_in'] = True
            return redirect(url_for('dashboard'))
        return "Invalid password!"
    
    return render_template_string(LOGIN_HTML)

@app.route('/api/stats')
@login_required
def api_stats():
    """Get bot statistics"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    stats = loop.run_until_complete(get_stats())
    return jsonify(stats)

async def get_stats():
    """Get database statistics"""
    async with aiosqlite.connect(DB_PATH) as db:
        stats = {}
        
        # Total users
        async with db.execute('SELECT COUNT(*) FROM users') as cursor:
            stats['total_users'] = (await cursor.fetchone())[0]
        
        # Total creatures
        async with db.execute('SELECT COUNT(*) FROM user_creatures') as cursor:
            stats['total_creatures'] = (await cursor.fetchone())[0]
        
        # Total battles
        async with db.execute('SELECT SUM(total_battles) FROM users') as cursor:
            stats['total_battles'] = (await cursor.fetchone())[0] or 0
        
        # Active premium users
        async with db.execute('SELECT COUNT(*) FROM users WHERE premium = 1') as cursor:
            stats['premium_users'] = (await cursor.fetchone())[0]
        
        # Total coins in economy
        async with db.execute('SELECT SUM(coins) FROM users') as cursor:
            stats['total_coins'] = (await cursor.fetchone())[0] or 0
        
        # Total gems in economy
        async with db.execute('SELECT SUM(gems) FROM users') as cursor:
            stats['total_gems'] = (await cursor.fetchone())[0] or 0
        
        return stats

@app.route('/api/users')
@login_required
def api_users():
    """Get user list"""
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    users = loop.run_until_complete(get_users())
    return jsonify(users)

async def get_users():
    """Get all users"""
    async with aiosqlite.connect(DB_PATH) as db:
        async with db.execute('''
            SELECT user_id, username, coins, gems, level, wins, losses, premium
            FROM users
            ORDER BY level DESC, coins DESC
            LIMIT 100
        ''') as cursor:
            rows = await cursor.fetchall()
            return [
                {
                    'id': r[0], 'name': r[1], 'coins': r[2], 'gems': r[3],
                    'level': r[4], 'wins': r[5], 'losses': r[6], 'premium': r[7]
                }
                for r in rows
            ]

# HTML Templates
LOGIN_HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Nexus Dashboard - Login</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .login-box {
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.3);
            width: 300px;
        }
        h2 { text-align: center; margin-bottom: 30px; color: #333; }
        input {
            width: 100%;
            padding: 12px;
            margin-bottom: 20px;
            border: 2px solid #ddd;
            border-radius: 5px;
            font-size: 14px;
        }
        button {
            width: 100%;
            padding: 12px;
            background: #667eea;
            color: white;
            border: none;
            border-radius: 5px;
            font-size: 16px;
            cursor: pointer;
        }
        button:hover { background: #764ba2; }
    </style>
</head>
<body>
    <div class="login-box">
        <h2>🎮 Nexus Dashboard</h2>
        <form method="POST">
            <input type="password" name="password" placeholder="Enter password" required>
            <button type="submit">Login</button>
        </form>
    </div>
</body>
</html>
'''

DASHBOARD_HTML = '''
<!DOCTYPE html>
<html>
<head>
    <title>Nexus Legends Ultimate - Dashboard</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: #0f0f23;
            color: #e0e0e0;
        }
        
        .header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.5);
        }
        
        .header h1 {
            color: white;
            font-size: 28px;
        }
        
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
            padding: 20px;
        }
        
        .stat-card {
            background: #1a1a2e;
            padding: 25px;
            border-radius: 10px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            border-left: 4px solid #667eea;
        }
        
        .stat-card h3 {
            color: #9ca3af;
            font-size: 14px;
            text-transform: uppercase;
            margin-bottom: 10px;
        }
        
        .stat-card .value {
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
        }
        
        .content {
            padding: 20px;
        }
        
        table {
            width: 100%;
            background: #1a1a2e;
            border-radius: 10px;
            overflow: hidden;
        }
        
        th, td {
            padding: 15px;
            text-align: left;
        }
        
        th {
            background: #667eea;
            color: white;
            font-weight: 600;
        }
        
        tr:nth-child(even) {
            background: #16162a;
        }
        
        .premium-badge {
            background: gold;
            color: #000;
            padding: 2px 8px;
            border-radius: 3px;
            font-size: 12px;
            font-weight: bold;
        }
    </style>
</head>
<body>
    <div class="header">
        <h1>🎮 Nexus Legends Ultimate - Dashboard</h1>
        <p>Real-time Bot Management & Analytics</p>
    </div>
    
    <div class="stats-grid" id="stats">
        <div class="stat-card">
            <h3>📊 Total Users</h3>
            <div class="value" id="total-users">Loading...</div>
        </div>
        <div class="stat-card">
            <h3>🐾 Total Creatures</h3>
            <div class="value" id="total-creatures">Loading...</div>
        </div>
        <div class="stat-card">
            <h3>⚔️ Total Battles</h3>
            <div class="value" id="total-battles">Loading...</div>
        </div>
        <div class="stat-card">
            <h3>👑 Premium Users</h3>
            <div class="value" id="premium-users">Loading...</div>
        </div>
        <div class="stat-card">
            <h3>💎 Total Coins</h3>
            <div class="value" id="total-coins">Loading...</div>
        </div>
        <div class="stat-card">
            <h3>💠 Total Gems</h3>
            <div class="value" id="total-gems">Loading...</div>
        </div>
    </div>
    
    <div class="content">
        <h2 style="margin-bottom: 20px;">Top Users</h2>
        <table id="users-table">
            <thead>
                <tr>
                    <th>User ID</th>
                    <th>Username</th>
                    <th>Level</th>
                    <th>Coins</th>
                    <th>Gems</th>
                    <th>W/L</th>
                    <th>Status</th>
                </tr>
            </thead>
            <tbody id="users-body">
                <tr><td colspan="7" style="text-align: center;">Loading...</td></tr>
            </tbody>
        </table>
    </div>
    
    <script>
        async function loadStats() {
            const response = await fetch('/api/stats');
            const stats = await response.json();
            
            document.getElementById('total-users').textContent = stats.total_users.toLocaleString();
            document.getElementById('total-creatures').textContent = stats.total_creatures.toLocaleString();
            document.getElementById('total-battles').textContent = stats.total_battles.toLocaleString();
            document.getElementById('premium-users').textContent = stats.premium_users.toLocaleString();
            document.getElementById('total-coins').textContent = stats.total_coins.toLocaleString();
            document.getElementById('total-gems').textContent = stats.total_gems.toLocaleString();
        }
        
        async function loadUsers() {
            const response = await fetch('/api/users');
            const users = await response.json();
            
            const tbody = document.getElementById('users-body');
            tbody.innerHTML = users.map(u => `
                <tr>
                    <td>${u.id}</td>
                    <td>${u.name}</td>
                    <td>${u.level}</td>
                    <td>${u.coins.toLocaleString()}</td>
                    <td>${u.gems}</td>
                    <td>${u.wins}/${u.losses}</td>
                    <td>${u.premium ? '<span class="premium-badge">PREMIUM</span>' : 'Free'}</td>
                </tr>
            `).join('');
        }
        
        // Load data on page load
        loadStats();
        loadUsers();
        
        // Refresh every 10 seconds
        setInterval(() => {
            loadStats();
            loadUsers();
        }, 10000);
    </script>
</body>
</html>
'''

if __name__ == '__main__':
    port = int(os.getenv('WEB_DASHBOARD_PORT', 8080))
    print(f"🌐 Web Dashboard running on http://localhost:{port}")
    print(f"🔑 Default password: admin123 (change in .env)")
    app.run(host='0.0.0.0', port=port, debug=True)
