# Python Symmetric Text Encryptor

A lightweight command-line interface (CLI) application built in Python for encrypting and decrypting plain-text messages using symmetric cryptography.

## Overview

This project demonstrates the practical implementation of symmetric key encryption using the `cryptography` library's `Fernet` module. Users can generate a new encryption key or input a shared key, then interact with a continuous terminal menu to encode readable strings into ciphertext and decode them back into plain text.

## Features

* **Dynamic Key Management:** Automatically generates a fresh, secure Fernet key on startup, or lets you paste an existing key to decrypt messages from someone else.
* **Symmetric Encryption:** Converts plain text into secure, URL-safe base64-encoded tokens.
* **Decryption:** Restores encrypted strings back to their original readable format.
* **Interactive CLI Menu:** Loops continuously with input validation until the user chooses to exit.
* **Graceful Exit:** Includes a timed delay upon exiting so users can read terminal feedback before the window closes.

## Prerequisites

* Python 3.6 or higher
* The `cryptography` library

## Installation & Usage

### 1. Clone the repository
```bash
git clone https://github.com
cd Python-Symmetric-Encryptor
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

### 4. Set up your key
* When prompted with `Do you already have a key? (yes/no):`, type **`no`** to generate a brand-new key (copy and save this key to share with your recipient).
* Type **`yes`** and paste the key if you are decrypting a message sent by someone else.

## Security Note

This script generates cryptographic keys dynamically at runtime using `Fernet.generate_key()` rather than storing hardcoded secrets in the source code. Because symmetric encryption uses the same key to lock and unlock data, make sure to share your generated key with your recipient through a secure channel.
