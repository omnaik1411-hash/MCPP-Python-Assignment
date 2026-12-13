for num in range(2, 101):          
    prime1 = True               

    for i in range(2, num):        
        if num % i == 0:        
            prime1 = False
            break                  

    if prime1:
        print(num)