# Password Manager

This project is a simple password manager written in Python.  
It allows users to securely store and view account passwords using encryption instead of plain text storage.

## Features

- Add new account passwords
- View stored passwords by decrypting them
- Passwords are never saved as plain text
- Uses symmetric encryption for security

## Security Approach

Passwords are encrypted using the **Fernet** encryption method from the `cryptography` library.  
Sensitive files such as the encryption key and password storage file are excluded from the repository using `.gitignore`.

This prevents accidental exposure of private data on GitHub and follows basic secure development practices.

## Technologies Used

- Python
- cryptography (Fernet)
- Git & GitHub

## How It Works

When the program runs, the user can:
- add a new password
- view existing passwords
- quit the application

All passwords are encrypted before being written to disk and decrypted only when displayed.

## Project Purpose

The goal of this project is to practice:
- basic encryption concepts
- secure file handling
- protecting sensitive data in version control systems
