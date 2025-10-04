#!/usr/bin/env python3
"""
Test script for validation functions
"""

from models import (
    validate_full_name_field, 
    validate_birth_date_field, 
    validate_phone_number_field, 
    validate_expected_salary_field,
    ApplicationData
)

def test_individual_validations():
    """Test individual field validations"""
    print("🧪 Testing individual field validations...")
    
    # Test full name validation
    try:
        result = validate_full_name_field("John Doe")
        print(f"✅ Full name validation: '{result}'")
    except Exception as e:
        print(f"❌ Full name validation failed: {e}")
    
    # Test birth date validation
    try:
        result = validate_birth_date_field("15.05.1990")
        print(f"✅ Birth date validation: '{result}'")
    except Exception as e:
        print(f"❌ Birth date validation failed: {e}")
    
    # Test phone validation with different formats
    test_phones = ["+998901234567", "998901234567", "901234567"]
    for phone in test_phones:
        try:
            result = validate_phone_number_field(phone)
            print(f"✅ Phone validation ({phone}): '{result}'")
        except Exception as e:
            print(f"❌ Phone validation failed ({phone}): {e}")
    
    # Test salary validation
    try:
        result = validate_expected_salary_field("5,000,000")
        print(f"✅ Salary validation: '{result}'")
    except Exception as e:
        print(f"❌ Salary validation failed: {e}")

def test_complete_application():
    """Test complete application validation"""
    print("\n🧪 Testing complete application validation...")
    
    try:
        app_data = ApplicationData(
            full_name="John Doe",
            birth_date="15.05.1990",
            profession="Software Developer",
            address="Tashkent, Uzbekistan",
            phone_number="+998901234567",
            has_car=True,
            previous_work="ABC Company",
            education="Bachelor's Degree",
            has_conviction=False,
            is_married=True,
            expected_salary="5,000,000",
            image_path=None
        )
        print(f"✅ Complete application validation successful: {app_data.full_name}")
    except Exception as e:
        print(f"❌ Complete application validation failed: {e}")

def test_invalid_data():
    """Test validation with invalid data"""
    print("\n🧪 Testing validation with invalid data...")
    
    # Test invalid full name
    try:
        validate_full_name_field("a")  # Too short
    except Exception as e:
        print(f"✅ Correctly caught invalid name: {e}")
    
    # Test invalid birth date
    try:
        validate_birth_date_field("01.01.2010")  # Too young
    except Exception as e:
        print(f"✅ Correctly caught invalid birth date: {e}")
    
    # Test invalid phone
    try:
        validate_phone_number_field("123")  # Invalid format
    except Exception as e:
        print(f"✅ Correctly caught invalid phone: {e}")
    
    # Test invalid phone formats
    invalid_phones = ["123", "1234567890", "998123"]  # Too short or invalid
    for phone in invalid_phones:
        try:
            validate_phone_number_field(phone)
            print(f"❌ Should have failed for invalid phone: {phone}")
        except Exception as e:
            print(f"✅ Correctly caught invalid phone ({phone}): {e}")
    
    # Test invalid salary
    try:
        validate_expected_salary_field("500")  # Too low
    except Exception as e:
        print(f"✅ Correctly caught invalid salary: {e}")

if __name__ == "__main__":
    test_individual_validations()
    test_complete_application()
    test_invalid_data()
    print("\n🎉 All validation tests completed!")
