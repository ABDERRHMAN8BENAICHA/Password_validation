def password_validation(password:str)->dict:
    errors = []
    special_letter = "!@#$%^&*()_+-"
    count_letter_Upper = 0
    count_special_letter = 0

    def check_length():
        if len(password) < 8:
            errors.append("Password must be at least 8 characters\n")

    def check_numbers():
        count_number = 0
        for chart in password:
            if chart.isnumeric():
                count_number += 1
        if count_number < 2:
            errors.append("The password must contain at least 2 numbers\n")

    check_length()
    check_numbers()
    for chart in password :
        if chart.isupper():
            count_letter_Upper += 1
    if count_letter_Upper < 1 :
        errors.append("password must contain at least one capital letter\n")
    for chart in password :
        if chart in special_letter :
            count_special_letter += 1
    if count_special_letter < 1 :
        errors.append("password must contain at least one special character\n")



    return {
        "is_valid": len(errors) == 0,
        "errors":"".join(errors)
    }

