def main():
    print("RUNNING UPDATED VERSION")
    full_name=input('Enter your full name: ').strip().title()
    roll=int(input('Enter your roll number: '))
    english=int(input('Enter your marks in English: '))
    maths=int(input('Enter your marks in Mathematics: '))
    cs=int(input('Enter your marks in Computer Science: '))
    print("1. Software Engineering")
    print("2. Artificial Intelligence")
    print("3. Computer Science")
    prefferance=input('Enter your preferred study program (1,2 or 3): ')
    prefferance=preff(prefferance)
    total=english+maths+cs
    average=calculate_average(english,maths,cs)
    grade=calculate_grade(average)
    result=pass_check(average,english,maths,cs)
    scolorship=scolorship_check(average,english,maths,cs)
    even_check=is_even(roll)
    print_report(full_name,roll,english,maths,cs,prefferance,total,average,grade,result,scolorship,even_check)


def calculate_average(x,y,z):
    return (x+y+z)/3

def preff(prefferance):
        match prefferance:
            case "1":
                return "Software Engineering"
            case "2":
                return "Artificial Intelligence"
            case "3":
                return "Computer Science"
            case _:
                return "Invalid Program"

def calculate_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"

def pass_check(a,english,maths,cs):
    if english>=40 and maths>=40 and cs>=40 and a>=50:
            return "PASSED"
    else:
        return "FAILED"

def scolorship_check(a,english,maths,cs):
    if a >= 85 or (a>=75 and english >= 70 and maths >= 70 and cs >=70):
        return "Eligible"
    else:
        return "Not Eligible"

def is_even(r):
    if r%2==0:
        return True
    else:
        return False



def print_report(name,roll,english,maths,cs,prefferance,total,average,grade,status,scolorship,type_roll):
    print("UNIVERSITY STUDENT REPORT")
    print("Academic Performance Summary")
    print(f"Student Name:      {name}")
    print(f"Roll Number:      {roll}")
    print(f"Study Program:      {prefferance}")
    print("----------------------------------")
    print("Academic Results")
    print("Subject	       Marks")
    print(f"English:      {english}")
    print(f"Mathematics:      {maths}")
    print(f"Computer Science:      {cs}")
    print(f"Total:      {total}")
    print("----------------------------------")
    print(f"Average: {average:.2f}")
    print(f"Grade: {grade}")
    print(f"Status: {status}")
    print(f"Scolorship: {scolorship}")
    print(f"Roll Number Type: {type_roll}")
    
    
    
            
        
main()