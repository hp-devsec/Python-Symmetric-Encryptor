# Imports Fernet. Symmetric Based encryption tool from cryptography library and time to add delays in the program.
from cryptography.fernet import Fernet
import time

# A fixed 32-byte base64-encoded key. Common practive would be to rotate the key and store securely. For this example, we are using a hardcoded key for simplicity.
key = b'8co-2s21sD3h27D_9L1x4-6z8y0w2v4u6t8s0r2q4p6='

# Initializes the Fernet cypher with the provided key.
f = Fernet(key)

# Starts an infinite loop to keep the CLI menu running until the user decided to exit.
while True: 

    # Displays menu options to the user.
    choice = input("Choose an option:\n1. Encrypt text\n2. Decrypt text\n3. Exit\nEnter your choice: ") 

    # Encrypt a plain-text message
    if choice == "1":
        text = input("Enter the text to encrypt: ")
        print("Encrypted text: ", f.encrypt(text.encode()).decode())

    # Decrypt an encrypted message and makes sure to catch anything that isn't a valid encrypted string. 
    elif choice == "2":
        text = input("Paste encrypted text for decryption: ")
        try:
            print("Decrypted text: ", f.decrypt(text.encode()).decode())
        except Exception:
            print("Invalid Encrypted text. Please try again.")

    # Stop the loop and close the program
    elif choice == "3":
        break

    #Catches invalid inputs and makes the user pick again.
    else:
        print("Invalid choice. Please pick again.")

# Once Choice 3 is selected and the loop breaks the user is notified the program is exiting. 
print("Exiting the program.")

# Adds a delay of 5 seconds before the program completely exits so the user can read the exit message. 
time.sleep(5)
