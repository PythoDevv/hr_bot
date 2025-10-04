#!/usr/bin/env python3
"""
Test script for HR Bot
This script tests the basic functionality without running the actual bot
"""

import sys
import os
from dotenv import load_dotenv

# Add current directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_imports():
    """Test if all modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        from config import BOT_TOKEN, DATABASE_URL, ADMIN_IDS
        print("✅ Config imported successfully")
    except Exception as e:
        print(f"❌ Config import failed: {e}")
        return False
    
    try:
        from database import Base, Admin, Group, User, Application
        print("✅ Database models imported successfully")
    except Exception as e:
        print(f"❌ Database models import failed: {e}")
        return False
    
    try:
        from models import ApplicationData
        print("✅ Pydantic models imported successfully")
    except Exception as e:
        print(f"❌ Pydantic models import failed: {e}")
        return False
    
    try:
        from keyboards import get_main_menu_keyboard
        print("✅ Keyboards imported successfully")
    except Exception as e:
        print(f"❌ Keyboards import failed: {e}")
        return False
    
    try:
        from handlers import admin, user, excel
        print("✅ Handlers imported successfully")
    except Exception as e:
        print(f"❌ Handlers import failed: {e}")
        return False
    
    return True

def test_validation():
    """Test data validation"""
    print("\n🧪 Testing data validation...")
    
    from models import ApplicationData
    
    # Test valid data
    try:
        valid_data = ApplicationData(
            full_name="Abdulloh Kimsanboyev",
            birth_date="1999-03-23",
            profession="Savdo vakili",
            address="Andijon shaxar, Navro'z MFY, Uch tegirmon 91a uy",
            phone_number="+998906268323",
            has_car=True,
            previous_work="First group, Nivea, Unilever",
            education="O'rta maxsus",
            has_conviction=False,
            is_married=True,
            expected_salary="5,000,000-8,000,000"
        )
        print("✅ Valid data validation passed")
    except Exception as e:
        print(f"❌ Valid data validation failed: {e}")
        return False
    
    # Test invalid data
    try:
        invalid_data = ApplicationData(
            full_name="A",  # Too short
            birth_date="2020-01-01",  # Too young
            profession="Test",
            address="Test",
            phone_number="123",  # Invalid phone
            education="Test",
            expected_salary="100"  # Too low
        )
        print("❌ Invalid data validation should have failed")
        return False
    except Exception as e:
        print("✅ Invalid data validation correctly failed")
    
    return True

def test_database_connection():
    """Test database connection"""
    print("\n🧪 Testing database connection...")
    
    try:
        from database import engine
        with engine.connect() as conn:
            result = conn.execute("SELECT 1")
            print("✅ Database connection successful")
            return True
    except Exception as e:
        print(f"❌ Database connection failed: {e}")
        print("Make sure PostgreSQL is running and database is created")
        return False

def main():
    print("🚀 HR Bot Test Suite")
    print("=" * 50)
    
    # Load environment variables
    load_dotenv()
    
    # Test imports
    if not test_imports():
        print("\n❌ Import tests failed")
        sys.exit(1)
    
    # Test validation
    if not test_validation():
        print("\n❌ Validation tests failed")
        sys.exit(1)
    
    # Test database connection
    if not test_database_connection():
        print("\n❌ Database connection test failed")
        print("Please run setup_database.py first")
        sys.exit(1)
    
    print("\n🎉 All tests passed!")
    print("\nNext steps:")
    print("1. Update .env file with your bot token and admin IDs")
    print("2. Run: python run.py")

if __name__ == "__main__":
    main()

