def password_validation(password:str)->dict:
    errors = ""
    is_valid = False
    if len(password) < 8 :
        errors += "Password must be at least 8 characters\n"
        is_valid = False
    else:
        is_valid = True
    count_number = 0
    for chart in password :
        if chart.isnumeric():
            count_number += 1
    if count_number < 2 :
        errors += "The password must contain at least 2 numbers\n"
        is_valid = False
    return {
        "is_valid": is_valid,
        "errors":errors
    }