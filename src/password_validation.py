def password_validation(password:str)->dict:
    errors = ""
    is_valid = True
    if len(password) < 8 :
        errors += "Password must be at least 8 characters\n"
        is_valid = False
    count_number = 0
    for chart in password :
        if chart.isnumeric():
            count_number += 1
    if count_number < 2 :
        errors += "The password must contain at least 2 numbers\n"
        is_valid = False
    count_letter_Upper = 0
    for chart in password :
        if chart.isupper():
            count_letter_Upper += 1
    if count_letter_Upper < 1 :
        errors += "password must contain at least one capital letter\n"
        is_valid = False
    special_letter = "!@#$%^&*()_+-"
    count_special_letter = 0
    for chart in password :
        if chart in special_letter :
            count_special_letter += 1
    if count_special_letter < 1 :
        errors += "password must contain at least one special character\n"
        is_valid = False

    return {
        "is_valid": is_valid,
        "errors":errors
    }