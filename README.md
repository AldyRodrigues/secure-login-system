# 🔐 Secure Login System

> A Python login system that **never stores plain-text passwords** — credentials are protected with salted hashing, the same approach used by real-world authentication systems.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white)
![Security](https://img.shields.io/badge/Security-PBKDF2%20%2B%20SHA--256-green?style=for-the-badge)

---

## 🧠 How it works

1. Each user gets a **unique random salt** generated with `os.urandom(16)`.
2. The password is hashed with **`hashlib.pbkdf2_hmac`** using **SHA-256** and **100,000 iterations**, making brute-force attacks slow and expensive.
3. Only the **username, salt, and hash** are stored in a local `users.txt` file.
4. At login, the typed password is hashed again with the stored salt and compared to the stored hash.

**The original password is never saved anywhere.** Even if the file leaks, the passwords cannot be recovered from the hashes.

---

## ✨ Features

- 👤 User registration with salted password hashing
- 🔑 Login validation by hash comparison
- 💾 Persistent storage in a text file, loaded automatically on startup
- 🖥️ Menu-driven terminal interface

---

## 🚀 How to run

```bash
python main.py
```

Then choose an option from the menu:

```text
1 - Register user
2 - Login
3 - Exit
```

---

## 📚 Concepts practiced

- Password hashing vs. encryption
- Salting and key derivation (PBKDF2)
- Dictionaries and lists for user storage
- File reading and writing with error handling
- Functions and modular code structure
