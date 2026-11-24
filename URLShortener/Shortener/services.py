def URLgenerator():
    import secrets
    import string
    
    characters = string.ascii_letters + string.digits
    short_url = ''.join(secrets.choice(characters) for _ in range(6))
    
    return short_url