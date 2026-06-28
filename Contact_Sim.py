import sys
from ContactData import Contact_Details

print("=============================================================================")
print("**--- Contact Book Manager --**")

while True:
    print("\n\n")
    print("=======---- Contact Book Dashboard ----=======")
    print("===========================================================================")
    print("1.) Add Contact")
    print("2.) Search Contact")
    print("3.) Delete Contact")
    print("4.) View All Contacts")
    print("0.) Exit")
    try:
        choice = int(input("Enter Here : "))
    except ValueError:
        print("Invalid input. Please enter a valid menu number.")
        continue
    if choice == 1:
        try:
            new_id = int(input("Enter new Contact ID (Numeric): "))
            if new_id in Contact_Details:
                print("Error: This Contact ID already exists!")
                print("================================================================")
                continue
            name = input("Enter Name: ")
            phone = input("Enter Phone: ")
            email = input("Enter Email: ")
            Contact_Details[new_id] = {
                "Name": name,
                "Phone": phone,
                "Email": email
            }
            with open("ContactData.py", "w") as file:
                file.write("Contact_Details = {\n")
                for c_id, info in Contact_Details.items():
                    file.write(f"    {c_id}: {{\n")
                    file.write(f'        "Name": "{info["Name"]}",\n')
                    file.write(f'        "Phone": "{info["Phone"]}",\n')
                    file.write(f'        "Email": "{info["Email"]}"\n')
                    file.write("    },\n")
                file.write("}\n")
            print("Successfully Added Contact")
            print("================================================================")
            with open("contact_logs.txt", "a") as log_file:
                log_file.write(f"{new_id} | Added | Name: {name}\n")
        except ValueError:
            print("Invalid Input. ID must be an integer.")
    elif choice == 2:
        search_id = int(input("Enter Contact ID to Search: "))
        if search_id in Contact_Details:
            print(f"\n=== Contact Found for ID: {search_id} ===")
            print(f"Name  : {Contact_Details[search_id]['Name']}")
            print(f"Phone : {Contact_Details[search_id]['Phone']}")
            print(f"Email : {Contact_Details[search_id]['Email']}")
            print("================================================================")
        else:
            print("Contact ID not found.")
            print("================================================================")
    elif choice == 3:
        del_id = int(input("Enter Contact ID to Delete: "))
        if del_id in Contact_Details:
            deleted_name = Contact_Details[del_id]['Name']
            del Contact_Details[del_id]
            with open("ContactData.py", "w") as file:
                file.write("Contact_Details = {\n")
                for c_id, info in Contact_Details.items():
                    file.write(f"    {c_id}: {{\n")
                    file.write(f'        "Name": "{info["Name"]}",\n')
                    file.write(f'        "Phone": "{info["Phone"]}",\n')
                    file.write(f'        "Email": "{info["Email"]}"\n')
                    file.write("    },\n")
                file.write("}\n")
                
            print("Successfully Deleted Contact")
            print("================================================================")
            with open("contact_logs.txt", "a") as log_file:
                log_file.write(f"{del_id} | Deleted | Name: {deleted_name}\n")
        else:
            print("Contact ID not found.")
            print("================================================================")
    elif choice == 4:
        print("\n=== All Saved Contacts ===")
        if not Contact_Details:
            print("No contacts found.")
        for c_id, info in Contact_Details.items():
            print(f"ID: {c_id} | Name: {info['Name']} | Phone: {info['Phone']} | Email: {info['Email']}")
        print("================================================================")

    elif choice == 0:
        print("================================================================")
        print("\t\t\t***---END---*** ")
        break
    else:
        print("Invalid Choice. Choose options between 0-4.")