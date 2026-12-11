# Python-Symmetric-Encryptor
A lightweight Python CLI application for symmetric text encryption and decryption.

Python Symmetric Text Encryptor

A lightweight command-line interface (CLI) application built in Python for encrypting and decrypting plain-text messages using symmetric cryptography.

Overview

This project demonstrates the practical implementation of symmetric key encryption using the cryptography library's Fernet module. Users can interact with a continuous terminal menu to encode readable strings into ciphertext and decode them back into plain text.

Features

• Symmetric Encryption: Converts plain text into secure, URL-safe base64-encoded tokens.
• Decryption: Restores encrypted strings back to their original readable format.
• Interactive CLI Menu: Loops continuously with input validation until the user chooses to exit.
• Graceful Exit: Includes a timed delay upon exiting so users can read terminal feedback before the window closes.

Prerequisites

• Python 3.6 or higher
• The cryptography library

## Installation & Usage

### 1. Clone the repository
```bash
git clone https://github.com
cd python-symmetric-encryptor
```

### 2. Install the required dependency
```bash
pip install cryptography
```

### 3. Run the script
```bash
python main.py
```
*(Note: Replace `main.py` with your actual filename if different.)*


Security Note

For educational and demonstration purposes, this script uses a static, hardcoded Fernet key so that encrypted messages can be decrypted across separate runs without external file storage. In a production environment, cryptographic keys should be generated dynamically using Fernet.generate_key(), rotated regularly, and stored securely outside the source code (such as in environment variables).
