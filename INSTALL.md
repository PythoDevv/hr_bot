# HR Bot - O'rnatish va Foydalanish Qo'llanmasi

## 🚀 Tez Boshlash

### 1. Kerakli Dasturlarni O'rnatish

```bash
# Python 3.8+ o'rnatilgan bo'lishi kerak
python3 --version

# PostgreSQL o'rnatish (Ubuntu/Debian)
sudo apt update
sudo apt install postgresql postgresql-contrib

# PostgreSQL o'rnatish (CentOS/RHEL)
sudo yum install postgresql-server postgresql-contrib
sudo postgresql-setup initdb
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### 2. Loyihani Yuklab Olish va O'rnatish

```bash
# Loyihani klonlash (agar Git dan foydalansangiz)
git clone <repository_url>
cd hr_bot

# Yoki loyihani zip fayl sifatida yuklab oling va oching
cd hr_bot

# Virtual environment yaratish (tavsiya etiladi)
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv/bin/activate  # Windows

# Kerakli paketlarni o'rnatish
pip install -r requirements.txt
```

### 3. Ma'lumotlar Bazasini Sozlash

```bash
# PostgreSQL ga kirish
sudo -u postgres psql

# Ma'lumotlar bazasini yaratish
CREATE DATABASE hr_bot_db;
CREATE USER hr_bot_user WITH PASSWORD 'your_secure_password';
GRANT ALL PRIVILEGES ON DATABASE hr_bot_db TO hr_bot_user;
\q

# Loyihada ma'lumotlar bazasini sozlash
python3 setup_database.py
```

### 4. Bot Token va Sozlamalarni O'rnatish

```bash
# .env faylini yaratish
cp .env.example .env

# .env faylini tahrirlash
nano .env
```

`.env` faylida quyidagi ma'lumotlarni to'ldiring:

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

### 5. Botni Ishga Tushirish

```bash
# Test qilish
python3 test_bot.py

# Botni ishga tushirish
python3 run.py
```

## 🔧 Bot Token Olish

1. [@BotFather](https://t.me/BotFather) ga o'ting
2. `/newbot` buyrug'ini yuboring
3. Bot nomini kiriting
4. Bot username ni kiriting (oxiri `_bot` bilan tugashi kerak)
5. Bot token ni oling va `.env` fayliga qo'shing

## 👥 Admin ID Olish

1. [@userinfobot](https://t.me/userinfobot) ga o'ting
2. `/start` buyrug'ini yuboring
3. Sizning ID ingizni oling
4. `.env` faylida `ADMIN_IDS` ga qo'shing

## 📊 Guruh ID Olish

1. Guruhga botni qo'shing
2. Guruhda `/start` buyrug'ini yuboring
3. [@userinfobot](https://t.me/userinfobot) dan guruh ID sini oling
4. Admin panel orqali guruhni qo'shing

## 🎯 Foydalanish

### Foydalanuvchilar uchun:

1. **Botni ishga tushirish**: `/start`
2. **Ishga ariza berish**: "📝 Ishga ariza berish" tugmasini bosing
3. **Ma'lumotlarni to'ldirish**: Bot ko'rsatgan yo'riqnomalarga amal qiling
4. **Arizani yuborish**: Barcha ma'lumotlarni tekshirib, tasdiqlang

### Adminlar uchun:

1. **Admin panelga kirish**: `/admin`
2. **Adminlarni boshqarish**: "👥 Adminlar" → "➕ Admin qo'shish"
3. **Guruhlarni boshqarish**: "📊 Guruhlar" → "➕ Guruh qo'shish"
4. **Xabar yuborish**: "📤 Xabar yuborish"
5. **Excel yuklab olish**: "📥 Excel yuklab olish"

## 🛠️ Muammolarni Hal Qilish

### Bot ishlamayapti:
- `.env` fayl to'g'ri sozlanganligini tekshiring
- Bot token to'g'ri ekanligini tekshiring
- Ma'lumotlar bazasi ishlayotganligini tekshiring

### Ma'lumotlar bazasi xatosi:
```bash
# PostgreSQL holatini tekshirish
sudo systemctl status postgresql

# Ma'lumotlar bazasini qayta yaratish
python3 setup_database.py
```

### Paketlar o'rnatilmagan:
```bash
# Paketlarni qayta o'rnatish
pip install -r requirements.txt --upgrade
```

## 📁 Fayl Tuzilishi

```
hr_bot/
├── handlers/           # Bot handlerlari
│   ├── admin.py       # Admin funksiyalari
│   ├── user.py        # Foydalanuvchi funksiyalari
│   └── excel.py       # Excel eksport
├── database.py        # Ma'lumotlar bazasi modellari
├── models.py          # Pydantic modellari
├── keyboards.py       # Klaviatura tugmalari
├── middleware.py      # Middleware
├── config.py          # Sozlamalar
├── main.py           # Asosiy bot fayli
├── run.py            # Ishga tushirish skripti
├── setup_database.py # Ma'lumotlar bazasi sozlash
├── test_bot.py       # Test skripti
├── requirements.txt  # Kerakli paketlar
└── README.md         # Hujjat
```

## 🔒 Xavfsizlik

- Bot token ni hech kimga bermang
- Ma'lumotlar bazasi parolini kuchli qiling
- Admin ID larni faqat ishonchli odamlarga bering
- Botni faqat ishonchli serverlarda ishga tushiring

## 📞 Yordam

Agar muammo yuz bersa:
1. `python3 test_bot.py` ni ishga tushiring
2. Xatoliklarni tekshiring
3. Log fayllarini ko'ring
4. GitHub da issue yarating
