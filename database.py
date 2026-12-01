import sqlite3

DB_NAME = "banking.db"


def get_conn():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS accounts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            balance REAL NOT NULL DEFAULT 0,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            type TEXT NOT NULL,
            amount REAL NOT NULL,
            balance_after REAL NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    """)

    conn.commit()
    conn.close()


def create_customer(name):
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO customers (name) VALUES (?)",
        (name,)
    )

    customer_id = cursor.lastrowid

    cursor.execute(
        "INSERT INTO accounts (customer_id, balance) VALUES (?, ?)",
        (customer_id, 0)
    )

    conn.commit()
    conn.close()

    return customer_id


def get_balance(customer_id):
    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE customer_id = ?",
        (customer_id,)
    )

    result = cursor.fetchone()

    conn.close()

    if result is None:
        return None

    return result[0]


def deposit_money(customer_id, amount):

    if amount <= 0:
        return "Deposit amount must be greater than zero."

    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE customer_id = ?",
        (customer_id,)
    )

    result = cursor.fetchone()

    if result is None:
        conn.close()
        return "Customer account not found."

    current_balance = result[0]

    new_balance = current_balance + amount

    # Update account balance
    cursor.execute(
        "UPDATE accounts SET balance = ? WHERE customer_id = ?",
        (new_balance, customer_id)
    )

    
    cursor.execute(
        """
        INSERT INTO transactions
        (customer_id, type, amount, balance_after)
        VALUES (?, ?, ?, ?)
        """,
        (customer_id, "DEPOSIT", amount, new_balance)
    )

    conn.commit()
    conn.close()

    return new_balance


def withdraw_money(customer_id, amount):

    if amount <= 0:
        return "Withdrawal amount must be greater than zero."

    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT balance FROM accounts WHERE customer_id = ?",
        (customer_id,)
    )

    result = cursor.fetchone()

    if result is None:
        conn.close()
        return "Customer account not found."

    current_balance = result[0]

    if amount > current_balance:
        conn.close()
        return "Insufficient balance."

    new_balance = current_balance - amount

    # Update account balance
    cursor.execute(
        "UPDATE accounts SET balance = ? WHERE customer_id = ?",
        (new_balance, customer_id)
    )

    # Save transaction
    cursor.execute(
        """
        INSERT INTO transactions
        (customer_id, type, amount, balance_after)
        VALUES (?, ?, ?, ?)
        """,
        (customer_id, "WITHDRAW", amount, new_balance)
    )

    conn.commit()
    conn.close()

    return new_balance




def get_transactions(customer_id):

    conn = get_conn()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT id, type, amount, balance_after
        FROM transactions
        WHERE customer_id = ?
        ORDER BY id DESC
        """,
        (customer_id,)
    )

    transactions = cursor.fetchall()

    conn.close()

    if not transactions:
        return "No transactions found."

    history = []

    for transaction in transactions:

        transaction_id, transaction_type, amount, balance_after = transaction

        history.append(
            f"Transaction ID: {transaction_id}\n"
            f"Type: {transaction_type}\n"
            f"Amount: ₹{amount}\n"
            f"Balance After: ₹{balance_after}"
        )

    return "\n\n".join(history)




if __name__ == "__main__":

    create_tables()

    print("Database created successfully.")

    # Create test customer
    cust_id = create_customer("XYZ")

    print(f"Customer ID: {cust_id}")

    # Deposit
    result = deposit_money(cust_id, 5000)
    print(f"After deposit: ₹{result}")

    # Withdraw
    result = withdraw_money(cust_id, 1000)
    print(f"After withdrawal: ₹{result}")

    # # Another deposit
    # result = deposit_money(cust_id, 2000)
    # print(f"After second deposit: ₹{result}")

    # Current balance
    print(f"\nCurrent Balance: ₹{get_balance(cust_id)}")

    # Transaction history
    print("\nTransaction History:")
    print(get_transactions(cust_id))
