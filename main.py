import validator
import utils

with open("students.txt","r") as f:
   for x in f:
       
        data = x.strip().split(",")
       
        if validator.datavalid(data) == True:
            name = data[0]
           
            if validator.namevalid(name) == True:
                boolean,marks_list = validator.marksvalid(data)
                if boolean == True :
                   average,max_marks,min_marks = utils.calculations(marks_list)
                   
                 
                
        
                
                

     
        
           
