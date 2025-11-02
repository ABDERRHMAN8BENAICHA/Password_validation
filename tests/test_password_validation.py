from src.password_validation import password_validation

def test_password_validation_false_pass_must_be_at_8_chart():
    assert password_validation("") == {"is_valid":False,"errors":"Password must be at least 8 characters\nThe password must contain at least 2 numbers\n"}

def test_password_validation_false_pass_must_be_at_2_numbers():
    assert password_validation("aqswdefrgt") == {"is_valid":False,"errors":"The password must contain at least 2 numbers\n"}

def test_password_validation_false_not_have_numbers():
    assert password_validation("aqswdefrgt") == {"is_valid":False,"errors":"The password must contain at least 2 numbers\n"}