
SCHOOL DATABASE PROJECT
-----------------------

Python + PostgreSQL CRUD system for managing teachers, students, and courses.

FILES:
- src/main.py ........... main menu and program
- src/funcion_handler.py  CRUD operations
- src/models.py .......... OOP classes (Teacher, Student, Course)
- src/db_connection.py ... local DB connection (ignored)
- src/db_connection_example.py ... public template
- files/diagram.png ...... database diagram

REQUIREMENTS:
- Python 3.x
- PostgreSQL
- psycopg2

INSTALL:
1. pip3 install psycopg2
2. Create PostgreSQL database: school
3. Copy db_connection_example.py → db_connection.py
   and fill your credentials.
4. Run:
   python3 src/main.py

DESCRIPTION:
- Add / Show / Remove teachers, students, courses
- Assign students to courses
- Uses OOP, transactions, and safe SQL queries
- Local credentials hidden via .gitignore
