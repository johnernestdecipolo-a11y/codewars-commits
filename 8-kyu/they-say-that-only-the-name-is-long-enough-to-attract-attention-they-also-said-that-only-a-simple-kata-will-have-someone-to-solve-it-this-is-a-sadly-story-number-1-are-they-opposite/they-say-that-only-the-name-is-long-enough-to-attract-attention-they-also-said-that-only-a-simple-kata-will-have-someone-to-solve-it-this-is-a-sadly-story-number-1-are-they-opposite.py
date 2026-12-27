def is_opposite(s1, s2):
    if not s1 or len(s1) != len(s2):
        return False
        
    for i in range(len(s1)):
        if s1[i].swapcase() != s2[i]:
            return False
            
    return True