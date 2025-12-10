"""
Author: Montavius Spratley Burford
Course: CSC 223
Assignment: M7 - Course Schedule with Trees

This file contains the main menu program.
It loads the schedule from courses.csv into both a BST-based
and an AVL-based schedule, and lets the user search the schedule
and compare tree heights.
"""

from schedule import Schedule


def print_menu() -> None:
    """
    Print the main menu options.
    """
    print("\nCourse Schedule System (Trees)")
    print("------------------------------")
    print("1. Display full schedule")
    print("2. Search by subject")
    print("3. Search by subject and catalog number")
    print("4. Search by instructor last name")
    print("5. Display tree heights (BST vs AVL)")
    print("6. Quit")


def choose_active_backend(bst_schedule: Schedule, avl_schedule: Schedule) -> Schedule:
    """
    Ask the user which backend they want to use for searching/printing
    during this run (BST or AVL). Returns the chosen Schedule object.
    """
    while True:
        print("\nChoose active backend for searches:")
        print("  1. BST (unbalanced)")
        print("  2. AVL (self-balancing)")
        choice = input("Enter choice (1-2): ").strip()

        if choice == "1":
            print("Using BSTMap backend for searches.")
            return bst_schedule
        elif choice == "2":
            print("Using AVLTreeMap backend for searches.")
            return avl_schedule
        else:
            print("Invalid choice. Please enter 1 or 2.")


def main() -> None:
    # Create both schedule objects (one BST, one AVL)
    bst_schedule = Schedule(backend="bst")
    avl_schedule = Schedule(backend="avl")

    # Load the CSV file into both trees
    try:
        filename = "courses_2023.csv"   # <-- your actual CSV file
        bst_schedule.load_from_csv(filename)
        avl_schedule.load_from_csv(filename)
        print(f"Schedule data loaded from {filename} into BST and AVL trees.")
    except FileNotFoundError:
        print("ERROR: courses_2023.csv not found in the project folder.")
        # If file missing, menu still works but schedule will be empty.

    # Let the user choose which backend to use for this run
    active_schedule = choose_active_backend(bst_schedule, avl_schedule)

    while True:
        print_menu()
        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            # Print all classes using the active backend
            active_schedule.print_all()

        elif choice == "2":
            # Search by subject
            subject = input("Enter subject (e.g. BIO, MDE): ")
            results = active_schedule.find_by_subject(subject)
            active_schedule.print_list(results)

        elif choice == "3":
            # Search by subject and catalog
            subject = input("Enter subject (e.g. BIO, MDE): ")
            catalog = input("Enter catalog number (e.g. 141): ")
            results = active_schedule.find_by_subject_catalog(subject, catalog)
            active_schedule.print_list(results)

        elif choice == "4":
            # Search by instructor last name
            last_name = input("Enter instructor last name (e.g. Abrahams): ")
            results = active_schedule.find_by_instructor_last_name(last_name)
            active_schedule.print_list(results)

        elif choice == "5":
            # Show the heights of both trees for comparison
            bst_height = bst_schedule.get_height()
            avl_height = avl_schedule.get_height()
            print("\nTree Height Comparison")
            print("----------------------")
            print(f"BST height : {bst_height}")
            print(f"AVL height : {avl_height}")
            print("(Height = number of edges on longest root-to-leaf path.)")

        elif choice == "6":
            print("Goodbye.")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
