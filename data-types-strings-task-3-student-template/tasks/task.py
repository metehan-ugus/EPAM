def replacer(s: str) -> str:

    temp_symbol = "^"
    
    s = s.replace('"', temp_symbol)

    s = s.replace("'", '"')

    s = s.replace(temp_symbol, "'")
    
    return s
