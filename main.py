
from services.crud import Crud
from datetime import datetime


class NaturalPersonCLI:

    def __init__(self):
        self.crud = Crud()

    @staticmethod
    def show_menu():
        print("\n" + "=" * 50)
        print("             NATURAL PERSON SYSTEM")
        print("=" * 50)
        print("1 - Register natural person")
        print("2 - Find person by CPF")
        print("3 - Update natural person")
        print("4 - Search person by name")
        print("5 - Delete natural person")
        print("0 - Exit")
        print("=" * 50)

    @staticmethod
    def get_date():
        while True:
            try:
                value = input("Birth date (DD/MM/YYYY): ")
                return datetime.strptime(value, "%d/%m/%Y").date()
            except ValueError:
                print("Invalid date! Please try again.")

    @staticmethod
    def get_person_data():
        name = input("Name: ")
        email = input("Email: ")

        active = input("Active? (Y/N): ").strip().upper() == "Y"

        cpf = input("CPF: ")

        while True:
            try:
                salary = float(
                    input("Salary: ").replace(",", ".")
                )
                break
            except ValueError:
                print("Invalid salary! Please enter a numeric value.")

        birth_date = NaturalPersonCLI.get_date()

        while True:
            gender = input("Gender (M/F/O): ").strip().upper()

            if gender in ("M", "F", "O"):
                break

            print("Invalid gender! Please enter M, F or O.")

        return name, email, active, cpf, salary, birth_date, gender

    def insert(self):
        print("\n--- REGISTER NATURAL PERSON ---")

        try:
            data = self.get_person_data()

            result = self.crud.insert_natural_person(*data)

            if result:
                print("\nSuccessfully registered!")
            else:
                print("\nRegistration failed!")

        except Exception as error:
            print(f"\nError registering person: {error}")

    def get_by_cpf(self):
        print("\n--- FIND PERSON BY CPF ---")

        cpf = input("Enter CPF: ")

        try:
            result = self.crud.get_natural_person_by_cpf(cpf)

            if result:
                print("\nPerson found successfully!")
                print("-" * 50)

                for key, value in vars(result).items():
                    print(f"{key}: {value}")

            else:
                print("\nPerson not found!")

        except Exception as error:
            print(f"\nError searching for person: {error}")

    def update(self):
        print("\n--- UPDATE NATURAL PERSON ---")

        try:
            print("Enter the updated person information:")

            data = self.get_person_data()

            result = self.crud.update_natural_person(*data)

            if result:
                print("\nSuccessfully updated!")
            else:
                print("\nUpdate failed!")

        except Exception as error:
            print(f"\nError updating person: {error}")

    def get_by_name(self):
        print("\n--- SEARCH PERSON BY NAME ---")

        name = input("Enter name or part of the name: ")

        try:
            results = self.crud.get_natural_person_by_name(name)

            if results:
                print(
                    f"\nSearch completed successfully! "
                    f"{len(results)} record(s) found."
                )

                for person in results:
                    print("-" * 50)

                    for key, value in vars(person).items():
                        print(f"{key}: {value}")

            else:
                print("\nNo people found!")

        except Exception as error:
            print(f"\nError searching for people: {error}")

    def delete(self):
        print("\n--- DELETE NATURAL PERSON ---")

        cpf = input("Enter CPF: ")

        confirm = input(
            f"Are you sure you want to delete CPF {cpf}? (Y/N): "
        ).strip().upper()

        if confirm != "Y":
            print("\nOperation cancelled.")
            return

        try:
            result = self.crud.delete_natural_person(cpf)

            if result:
                print("\nSuccessfully deleted!")
            else:
                print("\nDeletion failed!")

        except Exception as error:
            print(f"\nError deleting person: {error}")

    def run(self):

        while True:
            self.show_menu()

            option = input("Select an option: ").strip()

            if option == "1":
                self.insert()

            elif option == "2":
                self.get_by_cpf()

            elif option == "3":
                self.update()

            elif option == "4":
                self.get_by_name()

            elif option == "5":
                self.delete()

            elif option == "0":
                print("\nThank you for using Natural Person System!")
                print("Goodbye!")
                break

            else:
                print("\nInvalid option! Please try again.")

            input("\nPress ENTER to continue...")


if __name__ == "__main__":
    app = NaturalPersonCLI()
    app.run()
