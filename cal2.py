def calculator(x, y, op):             
    op = op.lower()                    
    if op == "a":                      
        return x + y                  
    elif op == "s":                    
        return x - y                   
    elif op == "m":                    
         return x * y                   
    elif op == "d":                   
        if y == 0:                     
            return "Cannot divide..."  
        return x / y                   
    else:                              
        return "Unknown operation"    
    
x = float(input("What is x: "))        
y = float(input("What is y: "))        
op = input("Choose A/S/M/D: ")         

result = calculator(x, y, op)          
print("Result:", result)