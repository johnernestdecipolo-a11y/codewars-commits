def boba_drunk(width, bobas):
    
    straw = width
    drank = 0
    
    for boba in bobas: 
        
        if boba > straw:
            return drank
        straw -= 1
        drank += 1
    
    return drank