def password_validation(password:str)->dict:
    return {
        "is_valid": False,
        "errors": "Password must be at least 8 characters"
    }