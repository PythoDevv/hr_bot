# Database Setup Guide

## 🗄️ PostgreSQL Installation

### Ubuntu/Debian:
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### CentOS/RHEL:
```bash
sudo yum install postgresql-server postgresql-contrib
sudo postgresql-setup initdb
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

## 🔧 Database Configuration

### Step 1: Create Database and User
```bash
# Connect to PostgreSQL as superuser
sudo -u postgres psql

# Create database
CREATE DATABASE hr_bot_db;

# Create user
CREATE USER hr_bot_user WITH PASSWORD 'your_secure_password';

# Grant privileges
GRANT ALL PRIVILEGES ON DATABASE hr_bot_db TO hr_bot_user;

# Exit PostgreSQL
\q
```

### Step 2: Update .env File
```env
BOT_TOKEN=your_bot_token_here
DATABASE_URL=postgresql://hr_bot_user:your_secure_password@localhost:5432/hr_bot_db
ADMIN_IDS=123456789,987654321
DB_HOST=localhost
DB_PORT=5432
DB_NAME=hr_bot_db
DB_USER=hr_bot_user
DB_PASSWORD=your_secure_password
```

### Step 3: Create Tables
```bash
# Using the simple setup script
python3.10 setup_database_simple.py

# Or using the full setup script
python3.10 setup_database.py
```

## 🧪 Test Database Connection

```bash
# Test connection
python3.10 -c "
from database import engine
with engine.connect() as conn:
    print('✅ Database connection successful')
"
```

## 🔍 Troubleshooting

### Database Connection Issues

1. **Check PostgreSQL is running:**
```bash
sudo systemctl status postgresql
```

2. **Check if database exists:**
```bash
sudo -u postgres psql -c "\l" | grep hr_bot_db
```

3. **Check user permissions:**
```bash
sudo -u postgres psql -c "\du" | grep hr_bot_user
```

4. **Reset database (if needed):**
```bash
sudo -u postgres psql -c "DROP DATABASE IF EXISTS hr_bot_db;"
sudo -u postgres psql -c "CREATE DATABASE hr_bot_db;"
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE hr_bot_db TO hr_bot_user;"
```

### Permission Issues

If you get permission errors:
```bash
# Grant additional permissions
sudo -u postgres psql -d hr_bot_db -c "GRANT ALL ON SCHEMA public TO hr_bot_user;"
sudo -u postgres psql -d hr_bot_db -c "GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO hr_bot_user;"
sudo -u postgres psql -d hr_bot_db -c "GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA public TO hr_bot_user;"
```

### Connection String Issues

Make sure your connection string format is correct:
```
postgresql://username:password@host:port/database_name
```

## 📊 Database Schema

The bot creates the following tables:

- **users** - Store user information
- **admins** - Store admin users
- **groups** - Store notification groups
- **applications** - Store job applications

## ✅ Verification

After setup, you should be able to:

1. **Connect to database:**
```bash
psql -h localhost -U hr_bot_user -d hr_bot_db
```

2. **See tables:**
```sql
\dt
```

3. **Run the bot:**
```bash
python3.10 run_python310.py
```

## 🎉 Success!

If everything is working, you should see:
```
🚀 Setting up HR Bot database tables...
==================================================
✅ Database connection successful
✅ All tables created successfully

🎉 Database setup completed successfully!
```

Your database is now ready for the HR bot! 🎉
