for num in range(2, 101):          
    primez = True               

    for i in range(2, num):        
        if num % i == 0:        
            primez = False
            break                  

    if prime1:
        print(num)
