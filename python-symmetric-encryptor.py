# Imports Fernet (symmetric encryption tool) from the cryptography library, and time to add delays in the program.
from cryptography.fernet import Fernet
import time

# Asks the user if they already have an encryption key from someone else.
has_key = input("Do you already have a key? (yes/no): ")

# If they say yes, it asks them to paste the key and converts it to bytes using .encode().
if has_key == "yes":
    key = input("Paste the key here: ").encode()

# If they say no (or anything else), it generates a brand-new, secure key and prints it on the screen.
else:
    key = Fernet.generate_key()
    print("Your new secret key is:", key.decode())

# Initializes the Fernet cipher with whichever key was chosen above.
f = Fernet(key)

# Starts an infinite loop to keep the CLI menu running until the user decides to exit.
while True:

    # Displays menu options to the user.
    choice = input("\nChoose an option:\n1. Encrypt text\n2. Decrypt text\n3. Exit\nEnter your choice: ")

    # Encrypts a plain-text message and converts the encrypted bytes back into readable text.
    if choice == "1":
        text = input("Enter the text to encrypt: ")
        print("Encrypted text:", f.encrypt(text.encode()).decode())

    # Decrypts an encrypted message and catches any errors if the text or key is invalid.
    elif choice == "2":
        text = input("Paste encrypted text for decryption: ")
        try:
            print("Decrypted text:", f.decrypt(text.encode()).decode())
        except Exception:
            print("Invalid encrypted text or wrong key. Please try again.")

    # Stops the loop and closes the program.
    elif choice == "3":
        break

    # Catches invalid menu inputs and makes the user pick again.
    else:
        print("Invalid choice. Please pick again.")

# Once Choice 3 is selected and the loop breaks, the user is notified the program is exiting.
print("Exiting the program.")

# Adds a delay of 5 seconds before the program completely exits so the user can read the exit message.
time.sleep(5)
