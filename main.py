import sqlite3

conn = sqlite3.connect('sql projects\school_classes_managment_db.db')

c = conn.cursor()

quit = False
print('Welcome to classes manager db')
class_num = 1
added_students = []

try:
    c.execute(f"""CREATE TABLE class{class_num} (
            name text,
            last_name text,
            fathers_name text,
            age text,
            month_of_birth text
            )""")
    
except:
    print('there is a class called class1....')

def add_student(name, last_name, fathers_name, age, month_of_birth, class_n):
    added_students.append((name, last_name, fathers_name, age, month_of_birth, class_n))
while not(quit):
    choice_input = input("""1_If you want to add a student write 1 
2_If you want to add a class write 2
3_If you want to show students in a specific table write 3
4_If you want to show students in a specific range write 4
5_If you want to know how many students you have in a specific table write 5
6_If you want to quit write 6
7_If you want to delete a student from a specific table write 7
""")
    if choice_input == '1':
        print("""Pleas enter these parameters:""")
        name_input = input('name:\t')
        lastname_input = input('lastname:\t')
        fathersname_input = input('fathers name:\t')
        age_input = input('age:\t')
        monthofbirth_input = input('month of birth:\t')
        class_input = input('class:\t')
        
        sure_input = input('Are you sure Y/N/Q').lower()
        
        if sure_input == 'y':
            add_student(name_input, lastname_input, fathersname_input, age_input, monthofbirth_input, class_input)
     
    if choice_input == '2':
        class_num += 1
                
        try:
            c.execute(f"""CREATE TABLE class{class_num} (
                name text,
                last_name text,
                fathers_name text,
                age text,
                month_of_birth text
                )""")
        except:
            print(f'there is a class called class{class_num}')
        print('Class added SUCCESFULLY!....')

    
    if choice_input == '6':
        quit = True

    if choice_input == '3':
        class_choice_input = int(input('pleas input which class you want students from'))

        try:
            c.execute(f'SELECT * FROM class{class_choice_input}')

            students = c.fetchall()

            print(students)
        except:
            print(f'sorry we dont have class{class_choice_input}')

    if choice_input == '4':
        classroom_input = input('pleas enter which class you want students from')

        
        try:
            c.execute(f'SELECT * FROM class{classroom_input}')

            range_input = int(input('please enter the range'))

            students = c.fetchmany(range_input)

            print(students)
        except:
            print(f'sorry we dont have class{classroom_input}')
    
    if choice_input == '5':
        class_choice_input = int(input('pleas input which class you want students from'))

        try:
            c.execute(f'SELECT * FROM class{class_choice_input}')

            students = c.fetchall()

            print(f'you have in class{class_choice_input} {len(students)}')
        except:
            print(f'sorry we dont have class{class_choice_input}')

    if choice_input == '7':
        class_choice_input_ = input('please enter which class you want to delete a student from')

        try:
            c.execute(f'SELECT rowid,* FROM class{int(class_choice_input_)}')
            students = c.fetchall()
            for student in students:
                print(student[0],student[1],student[2],student[3],student[4], student[5])
            student_input = int(input('please enter the student number to delete'))
            c.execute(f'DELETE from class{class_choice_input_} WHERE rowid = {student_input}')
            # c.execute("""DELETE from customers WHERE rowid = 2 """)

        except:
            print('sorry we cant delete that maybe you wrote a class_number never exists or you wrote a wrong student number')
   
for student_par in added_students:
    pars = (student_par[0]),(student_par[1]),(student_par[2]),(student_par[3]),(student_par[4])
    c.execute(f"INSERT INTO class{student_par[-1]} VALUES (?,?,?,?,?)",pars)

conn.commit()
conn.close()
