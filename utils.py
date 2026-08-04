def calculations(marks_list):
    average = sum(marks_list)/4
    max_marks = max(marks_list)
    min_marks = min(marks_list)
    
    if average >= 80 and average <= 100 :
        grade = "A"
    elif average >= 60 and average < 80 :
        grade = "B"
    elif average >=40 and average < 60 :
        grade = "C"
    else :
        grade = "D"
    return average,max_marks,min_marks

