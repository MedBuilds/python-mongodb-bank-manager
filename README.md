# 🏦 Bank Management System

A console-based Bank Management System built with **Python**, **MongoDB**, and **PyMongo**.

The application provides an interactive command-line interface for managing bank accounts and performing essential banking operations, including deposits and withdrawals.

## ✨ Features

### Account Management
- Create new bank accounts.
- Display all existing accounts.
- Search for accounts by account number.
- Update account information.
- Delete bank accounts.

### Banking Operations
- Deposit money into an account.
- Withdraw money from an account.
- Automatically update account balances.
- Generate sequential transaction numbers.
- Record transaction dates.
- Prevent withdrawals exceeding the available balance.

### Database Management
- Store account information in MongoDB.
- Manage nested documents and embedded arrays.
- Perform CRUD operations using PyMongo.
- Use MongoDB update and aggregation operators.

## 🛠️ Technologies

- **Python** – Application logic and functionality.
- **MongoDB** – NoSQL database.
- **PyMongo** – Python driver for MongoDB.

## 📂 Project Structure

```text
python-mongodb-bank-manager/
│
├── main.py
├── operations/
│   ├── __init__.py
│   ├── create.py
│   ├── read.py
│   ├── update.py
│   ├── delete.py
│   ├── deposit.py
│   └── withdrawal.py
│
├── comptes.json
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/MedBuilds/python-mongodb-bank-manager.git
```

### 2. Navigate to the project directory

```bash
cd python-mongodb-bank-manager
```

### 3. Install dependencies

```bash
pip install pymongo
```

### 4. Start MongoDB

Make sure your MongoDB server is running locally on the default port (`27017`).

### 5. Run the application

```bash
python main.py
```

## 🗄️ Database Structure

**Database:** `Bank`

**Collection:** `comptes`

Each account document contains:

| Field | Description |
|---|---|
| `_id` | Unique account identifier |
| `NumeroCpt` | Account number |
| `TypeCpt` | Account type |
| `solde` | Current account balance |
| `client` | Embedded client information |
| `Depots` | Array of deposit transactions |
| `Retrait` | Array of withdrawal transactions |

Each deposit and withdrawal record contains:
- `numop` – Transaction number.
- `dateop` – Transaction date.
- `montant` – Transaction amount.

## 📚 Learning Objectives

This project was developed to strengthen practical knowledge of:

- Python functions, conditions, loops, and data handling.
- MongoDB CRUD operations.
- Database integration using PyMongo.
- Nested documents and embedded arrays.
- MongoDB aggregation pipelines.
- Update operators such as `$push`, `$set`, and `$inc`.
- Basic data validation and banking logic.

## 👨‍💻 Author

**MedBuilds**

GitHub: [github.com/MedBuilds](https://github.com/MedBuilds)

---

*Developed as a practical project to strengthen Python programming skills and gain hands-on experience with MongoDB integration.*