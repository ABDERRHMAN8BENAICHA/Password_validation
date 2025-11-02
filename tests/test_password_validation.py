from src.password_validation import password_validation


def test_password_validation_is_call():
    password_validation("")

def test_password_validation():
    assert password_validation("") == {"is_valid":False,"errors":"Password must be at least 8 characters"}