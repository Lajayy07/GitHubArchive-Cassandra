"""

Name: Alex Wiley
Assignment: Week 3 - 3.3 Cassandra Integration

Purpose: Main program with display menu for end user to navigate through the Python
program as it is executing. 

"""
from cassandra_connector import (cass_connector, load_data)
from cassandra_features import (top_ten_users, top_ten_user_visual)

def display_menu():

    conn = cass_connector()

    if conn is None:
        print("Program cannot continue with a successful connection to Cassandra...")
        return

    while True:

        print("\nCassandra CRUD Menu")
        print("1 - Display top 10 Repo Owners")
        print("2 - Display top 10 Repo Owner Visual")
        print("3 - ")
        print("4 - ")
        print("5 - ")
        print("6 - ")
        print("7 - ")
        print("8 - Upload Data from JSON File")
        print("9 - Exit program")

        choice = input("Select option: ").strip()

        if choice == "1":
            top_ten_users(conn)

        elif choice == "2": 
            top_ten = top_ten_users(conn)
            top_ten_user_visual(top_ten)

        # elif choice == "3":
        #     low_review(conn)

        # elif choice == "4":
        #     custom_query(conn)

        # elif choice == "5":
        #     while True:
        #         print("Enter 'menu' at any time to return to main menu")
        #         choice = input("Would you like to add or remove a table column? ").strip().lower()

        #         if choice == "add":
        #             add_column(conn)

        #         elif choice in ("remove", "delete"):
        #             remove_column(conn)

        #         elif choice == "menu":
        #             break                   

        #         else:
        #             print("Invalid selection...")

        # elif choice == "6":
        #     drop_table(conn)

        # elif choice == "7":
        #     drop_keyspace(conn)

        elif choice == "8":
            load_data(conn)

        elif choice == "9":
            print("Program ended.")
            break

        else:
            print("Invalid option.")

def main():
    display_menu()

# Start application
if __name__ == "__main__":
    main()
