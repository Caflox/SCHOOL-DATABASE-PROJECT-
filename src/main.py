
# IMPORTS 

import psycopg2
import psycopg2.extras
import os 

import funcion_handler as fh 
from db_connection import get_connection

# CONNECTION 
conn=get_connection()


# MAIN FUNCTIONS: 

def add_functions(conn):
    while True:
        print("\n=== ADD MENU ===")
        print("[1] Add Teacher")
        print("[2] Add Student")
        print("[3] Add Course")
        print("[4] Add Student to Course")
        print("[5] Return to Main Menu")
        try:
            choice = int(input("\nSelect option: "))
        except ValueError:
            print("Invalid input.")
            continue
        add_actions = {
        1: lambda: fh.add_teacher(conn),
        2: lambda: fh.add_student(conn),
        3: lambda: fh.add_course(conn),
        4: lambda: fh.add_student_to_course(conn)
        }
        if choice == 5:
            break

        action = add_actions.get(choice)
        action() if action else print("Out of Range")

def show_functions(conn):
    while True:
        print("\n=== SHOW MENU ===")
        print("[1] Show Teachers")
        print("[2] Show Students")
        print("[3] Show Courses")
        print("[4] Return to Main")
        try:
            choice = int(input("\nSelect option: "))
        except ValueError:
            print("Invalid input.")
            continue
        show_actions = { 
            1: lambda: fh.show_teachers(conn),
            2: lambda: fh.show_students(conn),
            3: lambda: fh.show_course(conn)
        }
        if choice == 4: 
            break 
        action = show_actions.get(choice)
        action() if action else print("Out of Range")

def remove_functions(conn):
    while True:
        print("\n=== REMOVE MENU ===")
        print("[1] Remove Teacher")
        print("[2] Remove Student")
        print("[3] Remove Course")
        print("[4] Return to Main")
        try:
            choice = int(input("\nSelect option: "))
        except ValueError:
            print("Invalid input.")
            continue
        remove_actions = {
            1: lambda: fh.remove_teacher(conn),
            2: lambda: fh.remove_student(conn),
            3: lambda: fh.remove_course(conn)
        }
        if choice == 4:
            break
        action = remove_actions.get(choice)
        action() if action else print("Out of Range")

def main_menu(conn):
    while True:

            print("\n=== SCHOOL DATABASE ===")
            print("[1] Add Functions")
            print("[2] Show Functions")
            print("[3] Remove Functions")
            print("[4] EXIT")
            try:
                choice = int(input("\nSelect option: "))
            except ValueError:
                print("Invalid input.")
                continue
            menu_actions = {
                1: lambda: add_functions(conn), 
                2: lambda: show_functions(conn),
                3: lambda: remove_functions(conn)
                }
            if choice == 4:
                print("EXITING....")
                conn.close()
                break
            action = menu_actions.get(choice)
            action() if action else print("Out of Range")


if __name__ == "__main__":
    main_menu(conn)







