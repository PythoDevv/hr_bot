# HR Bot - Python 3.10 Setup Guide

## 🐍 Python 3.10 Installation

### Ubuntu/Debian:
```bash
sudo apt update
sudo apt install python3.10 python3.10-venv python3.10-dev python3.10-pip
```

### CentOS/RHEL:
```bash
sudo yum install python3.10 python3.10-devel python3.10-pip
```

### macOS (with Homebrew):
```bash
brew install python@3.10
```

## 🚀 Quick Setup

### Method 1: Automated Installation
```bash
# Run the automated installer
./install_python310.sh
```

### Method 2: Manual Installation
```bash
# 1. Create virtual environment with Python 3.10
python3.10 -m venv venv310

# 2. Activate virtual environment
source venv310/bin/activate

# 3. Upgrade pip
pip install --upgrade pip

# 4. Install requirements
pip install -r requirements.txt

# 5. Test installation
python3.10 test_bot.py
```

## 🗄️ Database Setup

### PostgreSQL Installation
```bash
# Ubuntu/Debian
sudo apt install postgresql postgresql-contrib

# CentOS/RHEL
sudo yum install postgresql-server postgresql-contrib
sudo postgresql-setup initdb
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### Database Configuration
```bash
# Connect to PostgreSQL
sudo -u postgres psql

# Create database and user
CREATE DATABASE hr_bot_db;
CREATE USER hr_bot_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE hr_bot_db TO hr_bot_user;
\q

# Setup database tables
python3.10 setup_database.py
```

## ⚙️ Configuration

### 1. Create .env file
```bash
cp .env.example .env
nano .env
```

### 2. Update .env with your settings
```env
BOT_TOKEN=1234567890:ABCDEFGHIJKLMNOPQRSTUVWXYZ
DATABASE_URL=postgresql://hr_bot_user:your_secure_password@localhost:5432/hr_bot_db
ADMIN_IDS=123456789,987654321
DB_HOST=localhost
DB_PORT=5432
DB_NAME=hr_bot_db
DB_USER=hr_bot_user
DB_PASSWORD=your_secure_password
```

## 🚀 Running the Bot

### Activate Environment and Run
```bash
# Activate virtual environment
source venv310/bin/activate

# Run the bot
python3.10 run_python310.py
```

### Or use the simple run command
```bash
python3.10 run_python310.py
```

## 🧪 Testing

### Test Installation
```bash
python3.10 test_bot.py
```

### Test Database Connection
```bash
python3.10 setup_database.py
```

## 📁 Project Structure
```
hr_bot/
├── venv310/              # Python 3.10 virtual environment
├── handlers/             # Bot handlers
├── database.py           # Database models
├── models.py             # Pydantic models
├── keyboards.py          # Telegram keyboards
├── middleware.py         # Bot middleware
├── config.py             # Configuration
├── main.py              # Main bot file
├── run_python310.py     # Python 3.10 runner
├── install_python310.sh # Automated installer
├── setup_database.py    # Database setup
├── test_bot.py          # Test script
├── requirements.txt     # Dependencies
└── .env                 # Environment variables
```

## 🔧 Troubleshooting

### Python Version Issues
```bash
# Check Python version
python3.10 --version

# If not found, install Python 3.10
sudo apt install python3.10 python3.10-venv python3.10-dev
```

### Package Installation Issues
```bash
# Clear pip cache
pip cache purge

# Reinstall requirements
pip install --no-cache-dir -r requirements.txt
```

### Database Connection Issues
```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Check database exists
sudo -u postgres psql -c "\l" | grep hr_bot_db

# Reset database
sudo -u postgres psql -c "DROP DATABASE IF EXISTS hr_bot_db;"
sudo -u postgres psql -c "CREATE DATABASE hr_bot_db;"
python3.10 setup_database.py
```

### Bot Token Issues
1. Get bot token from [@BotFather](https://t.me/BotFather)
2. Update .env file with correct token
3. Make sure bot is not already running elsewhere

## 🎯 Features

### For Users:
- 📝 Job application form
- ✅ Data validation
- 📷 Optional photo upload
- ℹ️ Bot information

### For Admins:
- 👥 Admin management
- 📊 Group management
- 📤 Broadcast messages
- 📥 Excel export
- 📊 Statistics

## 📞 Support

If you encounter issues:
1. Check Python version: `python3.10 --version`
2. Check requirements: `pip list`
3. Check database: `python3.10 setup_database.py`
4. Check logs in terminal output

## 🎉 Success!

Once everything is working, you should see:
```
🚀 Starting HR Bot (Python 3.10)
========================================
✅ Python version: 3.10.x
✅ All requirements are installed
✅ Environment variables are set
🤖 Starting bot...
```

Your HR bot is now ready to use! 🎉
