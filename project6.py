import os
import datetime

class JournalManager:
    def __init__(self, filename="Journal.txt"):
        self.filename = filename
    def add_entry(self):
        print("\n---Add a New Entry---")
        entry_text = input("Enter your Journal Entry: ").strip()

        if not entry_text:
            print("Error: Journal entry cannot be emty.")
            return
        timestamp= datetime.datetime.now().strftime("%Y-%M-%D %H:%M:%S")
        formatted_entry= f"[{timestamp}] {entry_text}"
        
        try:
            with open(self.filename, mode='a', encoding='utf-8') as file:
                file.write(formatted_entry)
            print("Success: Entry added successfully!")
        except PermissionError:
            print("Error: Permission Denied. unable to write to the file")
        except Exception as e :
            print(f"An unexpected error occurred while writing : {e}")
    def view_all_entries(self):
        print("\n--- All Journal Entries ---")
        try:
            with open(self.filename, mode='r', encoding='utf-8') as file:
                entries= file.readline()
            if not entries:
                print("Your Journal is empty.")
            else:
                print(entries)

        except FileNotFoundError:
            print("Error: No journal file found. Try adding an entry First.")
        except PermissionError:
            print("Erroe: Premission Denied. unable to read the file.")
        except Exception as e:
            print(f"An unexpected error occurred while reading : {e}")
    def search_entry(slef):
        print("\n---- Search for an Entry ---")
        keyword= input("Enter a key word or date (YYYY-MM-DD) to search: ").strip().lower()
        if not keyword:
            print("Error : Search term cannot be empty.")
            return
        try:
            found= False
            with open(slef.filename, mode='r', encoding='utf-8') as file:
                for line in file :
                    if keyword in line.lower():
                        print(line.strip())
                        found = True
            if not found:
                print(f"No entries found matching '{keyword}'.")
        except FileExistsError:
            print("Error: No journal file found to search. Try adding an entry first,")
        except Exception as e:
            print(f"An unexpected error occurred during search: {e}")
    def delete_all_entries(slef):
        print("\n ---- Delete All Entries ----")

        if not os.path.exists(slef.filename):
            print("Error: No journal file exiets to delete.")
            return
        confirm= input("Are you sure you want to permanetly delete all entries? (Yes/No): ").strip().lower()

        if confirm== 'yes':
            try:
                os.remove(slef.filename)
                print("Success: Journal file deleted successfully.")
            except FileNotFoundError:
                print("Error: The file was already deleted or doesn't exiet.")
            except PermissionError:
                print("Error: Permission denied. The file might be open or restriceted.")
            except Exception as e:
                print(f"An unexpected error occurred during deletion: {e}")
        else:
            print("Action canceled. Your Entries are Safe.")
def main():
    manager= JournalManager()
    while True:
        print("\nWlcome to Personal journal Manager!")
        print("please select an option")

        print("\n1. Add a New Entry")
        print("2. View All Entries")
        print("3. Search for an Entry")
        print("4. Delete All Entries")
        print("5. Exit")
        print("--------------------------------------")
        choice= input("Enter your choice : ").strip()
        if choice== '1':
            manager.add_entry()
        elif choice== '2':
            manager.view_all_entries()
        elif choice== '3':
            manager.search_entry()
        elif choice== '4':
            manager.delete_all_entries()
        elif choice== '5':
            print("\nThank you for using Personal Journal Manager. Goodbye!")
            break
        else:
            print("\nInvalide choice! Please Enter a Number Between 1 to 5.")
if __name__ == "__main__":
    main()
