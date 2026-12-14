import pprint
import psycopg2 as sql_connect

conn = sql_connect.connect(
    "host='127.0.0.1' dbname='jobportal' user='postgres' password='Iaysb@codes321'"
)
print(f"Database Connected Successfully -> {conn}")
cursor = conn.cursor()

try:
    while True:
        try:
            print(
                "\n1. Create Table\n2. Insert Data\n3. Fetch Data\n"
                "4. Update Data\n5. Delete Data\n6. Drop Table\n7. Exit"
            )
            choice = int(input("Enter your choice: "))

            match choice:
                case 1:
                    print("Creating table...")
                    cursor.execute("""
                        CREATE TABLE IF NOT EXISTS DATA(
                            id INT PRIMARY KEY, 
                            NAME VARCHAR(50) NOT NULL, 
                            EMAIL VARCHAR(100) NOT NULL, 
                            PASSWORD VARCHAR(100) NOT NULL
                        );
                    """)
                    conn.commit()
                    print("Table ready.")

                case 2:
                    print("Inserting Data...")
                    user_id = int(input("Enter ID: "))
                    name = input("Enter Name: ")
                    email = input("Enter Email: ")
                    password = input("Enter Password: ")
                    usr_data = (user_id, name, email, password)
                    cursor.execute(
                        "INSERT INTO DATA(id, NAME, EMAIL, PASSWORD) VALUES(%s, %s, %s, %s);",
                        usr_data,
                    )
                    conn.commit()  # Fixed: added missing commit
                    print("Data inserted.")

                case 3:
                    print("Fetching Data...")
                    cursor.execute("SELECT * FROM DATA;")
                    data = cursor.fetchall()
                    pprint.pprint(data)

                case 4:
                    print("Updating Data...")
                    user_id = int(input("Enter ID to update: "))
                    name = input("Enter new Name: ")
                    email = input("Enter new Email: ")
                    password = input("Enter new Password: ")
                    # Fixed: ordered tuple to match SQL placeholders
                    update_usr = (name, email, password, user_id)
                    cursor.execute(
                        "UPDATE DATA SET NAME=%s, EMAIL=%s, PASSWORD=%s WHERE id=%s;",
                        update_usr,
                    )
                    conn.commit()
                    print("Data updated.")

                case 5:
                    print("Deleting Data...")
                    user_id = int(input("Enter ID to delete: "))
                    cursor.execute("DELETE FROM DATA WHERE id=%s;", (user_id,))
                    conn.commit()
                    print("Data deleted.")

                case 6:
                    print("Dropping data table...")
                    cursor.execute("DROP TABLE IF EXISTS DATA;")
                    conn.commit()  # Fixed: added missing commit
                    print("Table dropped.")

                case 7:
                    print("Exiting...")
                    break

                case _:
                    print("Invalid choice. Please enter a number between 1 and 7.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")
        except sql_connect.Error as e:
            conn.rollback()  # Fixed: resets aborted transaction on error
            print("Database error occurred:", e)
        except Exception as e:
            print("An error occurred:", e)

finally:
    # Clean up connections safely on exit
    cursor.close()
    conn.close()
    print("Database connection closed.")
