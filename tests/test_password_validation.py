from src.password_validation import password_validation

def test_password_validation_false_pass_must_be_at_8_chart():
    assert password_validation("") == {"is_valid":False,"errors":"Password must be at least 8 characters\nThe password must contain at least 2 numbers\npassword must contain at least one capital letter\npassword must contain at least one special character\n"}

def test_password_validation_false_pass_must_be_at_2_numbers():
    assert password_validation("aqswdefrgt") == {"is_valid":False,"errors":"The password must contain at least 2 numbers\npassword must contain at least one capital letter\npassword must contain at least one special character\n"}

def test_password_validation_false_not_have_numbers():
    assert password_validation("aqswdefrgt") == {"is_valid":False,"errors":"The password must contain at least 2 numbers\npassword must contain at least one capital letter\npassword must contain at least one special character\n"}

def test_password_validation_false_pass_not_have_letter_Upper():
    assert password_validation("aqswdef32rgt") == {"is_valid":False,"errors":"password must contain at least one capital letter\npassword must contain at least one special character\n"}

def test_password_validation_false_pass_not_have_special_letter():
    assert password_validation("aqSwdef32rgt") == {"is_valid":False,"errors":"password must contain at least one special character\n"}


def test_password_validation_ture():
    assert password_validation("1asDfgh1+") == {"is_valid":True,"errors":""}