import validator


with open("students.txt","r") as f:
    for x in f:
        data = x.strip().split()
        if validator.datavalid(data) == True :
            name = data[0]
            print(name)
        
           
        
