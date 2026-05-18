def user_details():
    name=str(input("Enter student name: "))
    Backend=int(input("Enter Backend marks: "))
    Frontend=int(input("Enter Frontend marks: "))
    Design=int(input("Enter Design marks: "))

    average=(Backend+Frontend+Design)/3
    
    return name,Backend,Frontend,Design, average
    
   

def calculate_grade(average):
    if average >= 80:
        return 'A'
    elif average >= 70:
        return 'B'
    elif average >= 60:
        return 'C'
    elif average >= 50:
        return 'D'
    else:
        return 'E'

def report():
    name ,Backend,Frontend,Design,average = user_details()
    grade=calculate_grade(average)
    report={
    'name':name ,
    'Backend':Backend ,
    'Frontend':Frontend ,
    'Design':Design,
    'average':average,
    'grade':grade


     }

    print (report)

report()   
    



