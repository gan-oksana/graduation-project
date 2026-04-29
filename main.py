import psycopg2
from datetime import date

def connect_db():
    conn = psycopg2.connect(
        dbname="carsharing_database",
        user="postgres",
        password="alex24122015",
        host="localhost",
        port="5432"
    )
    return conn

def initialize_db(conn):
    with conn.cursor() as cur:
        query_users = """CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL
        );"""
        query_cars = """CREATE TABLE IF NOT EXISTS cars (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            car_model TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 1   
        ); """
        query_bookings = """CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            car_id INTEGER,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id),
            FOREIGN KEY(car_id) REFERENCES cars(id)
        ); """
        query_m2m = """CREATE TABLE IF NOT EXISTS m2m_users_booking (
            users_id INTEGER REFERENCES users(id) ON DELITE CASCADE,
            cars_id INTEGER REFERENCES cars(id) ON DELETE CASCADE,
            quantity INTEGER NOT NULL,
            PRIMARY KEY(users_id, cars_id);
        """
        cur.execute(query_users)
        cur.execute(query_cars)
        cur.execute(query_bookings)
        cur.execute(query_m2m)
        conn.commit()


def add_user(conn):
    with conn.cursor() as cur:
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        query = """
            INSERT INTO users (name, email) VALUES (%s, %s)", (name, email))
        """
        cur.execute(query, (name, email))
        conn.commit()

def add_car(conn):
    with conn.cursor() as cur:
        car_model = input("Enter the car model: ")
        query = """
        INSERT INTO cars (car_model) VALUES (%s);
        """
    cur.execute(query, (car_model, ))
    conn.commit()

def book_car(conn):
    with conn.cursor() as cur:
        user_id = int(input("Enter the user's ID: "))
        car_id = int(input("Enter the car's ID: "))
        start_time = input("Enter the booking start time (YYYY-MM-DD HH:MM): ")
        end_time = input("Enter the end time of the booking (YYYY-MM-DD HH:MM): ")
        query = """
        INSERT INTO book_car (user_id, car_id, start_time, end_time) VALUES (%s, %s, %s, %s);
        """
    cur.execute(query, (user_id, car_id, start_time, end_time))
    conn.commit()

    available = cur.fetchone()
    if available and available[0] == 1:
        query = """
        INSERT INTO bookings (user_id, car_id, start_time, end_time) VALUES (%s, %s, %s, %s)",
                       (user_id, car_id, start_time, end_time)); """
        cur.execute("UPDATE cars SET available = 0 WHERE id = %s", (car_id,))
        conn.commit()
        print("Booking is successful")
    else:
        print("Error: the car is unavailable")
    conn.commit()


def main():
    with connect_db() as conn:
        print("Connected to database successfully!")
    initialize_db(conn)
    print("Initialized database")

    is_exit = False
    while not is_exit:
        user_choice = input("0 - exit\n"
                            "1 - Add a user\n"
                            "2 - Add a car model\n"
                            "3 - Add a book_car\n"
                            "Enter an action number: ")
        if user_choice == "0":
            is_exit = True
        elif user_choice == "1":
            add_user(conn)
        elif user_choice == "2":
            add_car(conn)
        elif user_choice == "3":
            book_car(conn)

    main()

