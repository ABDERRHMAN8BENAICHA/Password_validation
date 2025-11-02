def password_validation(password:str)->dict:
    errors = ""
    is_valid = False
    if len(password) < 8 :
        errors += "Password must be at least 8 characters"
        is_valid = False
    else:
        is_valid = True
    return {
        "is_valid": is_valid,
        "errors":errors
    }