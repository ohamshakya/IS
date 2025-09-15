def decrypt_rail_fence(cipher, key):
    rail = [['\n' for i in range(len(cipher))]
                  for j in range(key)]
    
    dir_down = None  
    row, col = 0, 0   


    for i in range(len(cipher)):
     
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        rail[row][col] = '*' 
        col += 1
        row += 1 if dir_down else -1
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and index < len(cipher):
                rail[i][j] = cipher[index]
                index += 1

    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
    
        if row == 0:
            dir_down = True
        if row == key-1:
            dir_down = False

        if rail[row][col] != '\n':
            result.append(rail[row][col])
            col += 1

        row += 1 if dir_down else -1

    return "".join(result) 

print(decrypt_rail_fence("hloolelwrd", 2))