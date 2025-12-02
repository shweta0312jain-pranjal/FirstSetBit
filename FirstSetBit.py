def firstSetBit(n):
    if n == 0:
        return -1
    
    position = 1
    while n > 0:
        if n & 1:      
            return position
        n = n >> 1    
        position += 1

    return -1


number = int(input("Enter a number: "))
pos = firstSetBit(number)

if pos == -1:
    print("No set bit found")
else:
    print("First set bit position:", pos)