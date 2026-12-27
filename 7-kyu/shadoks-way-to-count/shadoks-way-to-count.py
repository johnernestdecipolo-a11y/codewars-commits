#return the shadok's way to say an integer
def shadok(n:int) -> str:
    if n == 0:
        return "GA"
    
    syllables = ["GA", "BU", "ZO", "MEU"]
    word = []
    
    while n > 0:
        word.append(syllables[n % 4])
        n //= 4
        
        
    return "".join(word[::-1])