
#To check if the required data is their or not of a student.
def datavalid(data: list) -> bool:
    return len(data)==5

#To check if the the student name is correct or not.
def namevalid(name: str) -> bool:
    return name.isalpha()

#To check if given marks are valid are not.
def marksvalid(data: list) -> bool:
    not_valid = 0
    for x in range(1,5):
        
        marks = data[x]
        if marks.isdigit():    
            if int(marks)<0 or int(marks)>100 :
                not_valid += 1
            if not_valid > 0:
                return False,not_valid
        else :
            return False,not_valid
    return True
        
            
    

