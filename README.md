# Mod_351_SBA
Overview
You will develop a simple Contact Book console application. This project integrates topics from Modules 1-4, including input/output, data types, conditionals, loops, functions, data structures (lists/dictionaries), and exception handling. The Contact Book allows a user to store, view, search, and delete contact entries. Each contact will have a name and phone number (you can also include email or address optionally). The program will provide a menu for the user to choose actions.

Requirements
Your Contact Book application should support the following features:

Add a New Contact: Prompt the user for a name and phone number. Store this contact in the contact list (or dictionary). Ensure that a name can only exist once (if the user tries to add a name that already exists, print a message and do not duplicate the entry).
View All Contacts: Display a list of all contacts currently stored, showing each contact’s name and phone number. If there are no contacts, print a message saying the contact list is empty.
Search for a Contact: Ask the user for a name (or part of a name) to search. Display any contacts that match (this can be an exact match or, for an extra challenge, allow partial matches). If no match is found, inform the user.
Delete a Contact: Ask the user for the name of the contact to delete. If the contact exists, remove it from the list and confirm deletion. If it doesn’t exist, print a message stating so.
Exit: Exit the program.
The program should use a loop to show the menu after each action (except exit). The menu can be text-based, for example:


Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5):
Important implementation details:

Use a dictionary to store contacts, where the key is the contact name and the value is the phone number (this ensures names are unique and allows efficient lookup for search/delete).
Implement each feature in a separate function (e.g., add_contact, view_contacts, search_contact, delete_contact) to practice function design. You can have these functions take the contacts dictionary as a parameter and modify it as needed.
Include input validation: if the user enters an invalid menu choice (not 1-5), display an error and show the menu again. For adding contacts, ensure phone number input is reasonable (for simplicity, you can decide what constitutes a valid phone number, e.g., contains only digits or certain length).
Use try/except blocks where appropriate, for example to catch unexpected errors or handle cases like converting input to an integer for the menu choice.
Optional enhancements (for extra credit or practice):

Allow multiple phone numbers per contact (using a list for each entry’s phone numbers).
Save contacts to a file and load them on program start (requires file I/O, which is beyond the core scope of Modules 1-4, so only attempt if you’re comfortable).
Implement sorting when viewing contacts (e.g., display in alphabetical order by name).
Submission for Project
Submit the following via a link to a single GitHub repository containing all the files:

Your code file, e.g., contact_book.py.
Example interaction logs: copy and paste the console output from a test run of your program demonstrating:
Adding at least two contacts (including one duplicate attempt to show how it’s handled).
Viewing contacts.

Searching for a contact (one successful search and one unsuccessful search).
Deleting a contact.
Exiting the program.
A brief write-up (can be comments in the code or a separate document) explaining how you structured your program (what functions you used, how data flows, any challenges faced and how you solved them).
Make sure to double-check that your project runs without errors and your quiz answers are clearly indicated. Good luck, and congratulations on completing Python Essentials 1!

Output results:
Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): 1
Enter contact name: Billy 
Enter phone number (digits only, 7-15 digits): 9106399139
Contact 'Billy' added successfully!

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): 2

--- All Contacts ---
Name: Billy | Phone: 9106399139
--------------------

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): 3
Enter name (or part of a name) to search: Billy

--- Search Results ---
Name: Billy | Phone: 9106399139
----------------------

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact
4. Delete Contact
5. Exit
Enter your choice (1-5): 4
Enter the name of the contact to delete: Billly
Contact 'Billly' not found.

Contact Book Menu:
1. Add New Contact
2. View All Contacts
3. Search Contact