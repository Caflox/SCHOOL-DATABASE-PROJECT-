# FUNCION HANDLER 
# __________________________________________________
from models import Teacher, Student, Course  
import psycopg2
import psycopg2.extras

# ADD FUNCTIONS 
#  __________________________________________________
#  __________________________________________________

def add_teacher(conn):
    name =  input("enter Teacher's name: ")
    surname =  input("enter Teacher's surname: ")
    degree =  input("enter Teacher's degree: ")

    new_teacher = Teacher(name, surname, degree)
    try: 
        with conn: 
            with conn.cursor() as cur: 
                cur.execute( 
                    "INSERT INTO teacher (name, surname, degree) VALUES(%s, %s, %s)",
                    (new_teacher.name, new_teacher.surname, new_teacher.degree)
                )
                print(f"Teacher {new_teacher.name} {new_teacher.surname} added to database")

    except Exception as e: 
            print(f"Error as {e}")
            conn.rollback()
#  __________________________________________________
            
def add_student(conn):
    name = input("enter Student's name: ")
    surname = input("enter Student's surname: ")
    grade = input("enter Student's grade: ")

    new_student = Student(name, surname, grade)

    try:
        with conn:
            with conn.cursor() as cur: 
                cur.execute(
                    "INSERT INTO student (name, surname, grade) VALUES(%s, %s, %s)",
                    (new_student.name, new_student.surname, new_student.grade)
                )
                print(f"Student {new_student.name} {new_student.surname} added to database")

    except Exception as e:
        print(f"Error as {e}")
        conn.rollback()


#  __________________________________________________
        
def add_course(conn):
    name = input("enter Course's name: ")
    show_teachers(conn)
    teacher_id = int(input("enter Teacher_ID: "))

    new_course = Course(name, teacher_id)

    try:
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO course (name, teacher_id) VALUES(%s, %s)",
                    (new_course.name, new_course.teacher_id)
                )
                print(f"Course {new_course.name} added to database")

    except Exception as e:
        print(f"Error is {e}")
        conn.rollback()

def add_student_to_course(conn):
    show_students(conn)
    student_id = input("select student ID: ")
    show_course(conn)
    course_id = input("select course ID: ")

    try: 
        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO student_course (student_id, course_id) VALUES(%s, %s)",
                    (student_id, course_id)
                )
                print(f"Student with ID {student_id} is added to Course with ID {course_id}")
    except Exception as e:
        print(f"Error is {e}")
        conn.rollback()


# SHOW FUNCTIONS 
#__________________________________________________
# __________________________________________________

def show_teachers(conn):
    try:
        with conn:
            with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                cur.execute(
                    """
                    select teacher.teacher_id , teacher.degree, teacher.name, teacher.surname, string_agg(course.name, ', ') as courses 
                    from teacher
                    left join course on teacher.teacher_id = course.teacher_id
                    group by teacher.teacher_id , teacher.degree, teacher.name, teacher.surname
                    order by teacher.teacher_id
                    """
                )
                teachers=cur.fetchall()
                print("Teachers list: ")
                print()
                for teacher in teachers:
                    print(
                        f"       Teacher: {teacher[1]}. {teacher[2]} {teacher[3]}, ID:{teacher[0]}\n"
                        f"       Courses: {teacher[4]}"
                    )
                    print()
    except Exception as e: 
        print(f"Error as {e}")

def show_students(conn):
    try:
        with conn:
            with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                cur.execute(
                    """
                    SELECT student.student_id , student.name ,student.surname , STRING_AGG(course.name, ', ') as courses
                    FROM student_course
                    FULL JOIN student ON student_course.student_id = student.student_id 
                    LEFT JOIN course ON student_course.course_id  = course.course_id 
                    group by student.student_id, student.name, student.surname
                    ORDER BY student.student_id
                    """
                )
                students=cur.fetchall()
                print("Student list: ")
                print()
                for student in students:
                    print(
                        f"       Student: {student[1]} {student[2]}, ID: {student[0]}\n"      
                        f"       Courses: {student[3]}" 
                    )
                    print()
    except Exception as e: 
        print(f"Error as {e}")

def show_course(conn):
    try: 
        with conn:
            with conn.cursor(cursor_factory=psycopg2.extras.DictCursor) as cur:
                cur.execute(
                    """
                    SELECT course.course_id, course.name, teacher.degree, teacher.name, teacher.surname, STRING_AGG(student.name || ' ' || student.surname, ', ') as students
                    FROM course 
                    LEFT JOIN teacher ON teacher.teacher_id  = course.teacher_id 
                    LEFT JOIN student_course ON student_course.course_id  = course.course_id 
                    LEFT JOIN student ON student.student_id = student_course.student_id 
                    GROUP BY course.course_id, course.name , teacher.degree, teacher.name, teacher.surname 
                    ORDER BY course."name" 
                    """
                )
                courses = cur.fetchall() 
                print("Course list: ")
                print()
                for course in courses:
                    print(
                    f"Course: {course[1]}, Course ID:{course[0]}\n"  
                    f"       Teacher: {course[2]} {course[3]} {course[4]}\n"    
                    f"       Students: {course[5]}"
                    )
                    print()
    except Exception as e:
        print(f"Error is {e}")
                
# REMOVE FUNCTIONS 
#__________________________________________________
# __________________________________________________
        
def remove_teacher(conn):
    show_teachers(conn)
    try:
        teacher_id = int(input("enter Teacher ID to delete: "))
    except Exception as e: 
        print(f"Error is {e}")
    
    try: 
        with conn: 
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM teacher WHERE teacher_id = %s", (teacher_id,)
                )
                print(f"Teacher with ID: {teacher_id} deleted.")
    
    except Exception as e: 
        print(f"Error is {e}")
        conn.rollback()

def remove_student(conn):
    show_students(conn)
    try:
        student_id = int(input("enter Student ID to delete: "))
    except Exception as e: 
        print(f"Error is {e}")
    
    try: 
        with conn: 
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM student WHERE student_id = %s", (student_id,)
                )
                print(f"Student with ID: {student_id} deleted.")
    
    except Exception as e: 
        print(f"Error is {e}")
        conn.rollback()

def remove_course(conn):
    show_course(conn)
    try:
        course_id = int(input("enter Course ID to delete: "))
    except Exception as e: 
        print(f"Error is {e}")
    
    try: 
        with conn: 
            with conn.cursor() as cur:
                cur.execute(
                    "DELETE FROM course WHERE course_id = %s", (course_id,)
                )
                print(f"Course with ID: {course_id} deleted.")
    
    except Exception as e: 
        print(f"Error is {e}")
        conn.rollback()

    


