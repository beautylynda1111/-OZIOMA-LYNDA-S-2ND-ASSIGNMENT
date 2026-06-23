def validate_credentials(username, password):

    results = {
        "username_valid": True,
        "password_valid": True,
        "errors": []
    }

    # Username Checks

    if len(username) < 6:
        results["username_valid"] = False
        results["errors"].append(
            "Username must contain at least 6 characters."
        )

    if " " in username:
        results["username_valid"] = False
        results["errors"].append(
            "Username cannot contain spaces."
        )

    if not username[0].isalpha():
        results["username_valid"] = False
        results["errors"].append(
            "Username must start with a letter."
        )

    # Password Counters

    uppercase = 0
    lowercase = 0
    digits = 0
    special = 0

    for char in password:

        if char.isupper():
            uppercase += 1

        elif char.islower():
            lowercase += 1

        elif char.isdigit():
            digits += 1

        else:
            special += 1

    # Password Checks

    if len(password) < 8:
        results["password_valid"] = False
        results["errors"].append(
            "Password must contain at least 8 characters."
        )

    if uppercase == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password needs at least one uppercase letter."
        )

    if lowercase == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password needs at least one lowercase letter."
        )

    if digits == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password needs at least one digit."
        )

    if special == 0:
        results["password_valid"] = False
        results["errors"].append(
            "Password needs at least one special character."
        )

    results["uppercase"] = uppercase
    results["lowercase"] = lowercase
    results["digits"] = digits
    results["special"] = special

    return results