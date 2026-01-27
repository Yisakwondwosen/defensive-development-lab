import sqlite3

# --- PART A: VULNERABLE CODE ---
def vulnerable_get_user(db_connection, username):
    """
    DANGER: Uses string formatting. 
    Vulnerable to SQL Injection.
    """
    query = f"SELECT * FROM users WHERE username = '{username}'"
    cursor = db_connection.execute(query)
    return cursor.fetchone()

# --- PART B: SECURE CODE ---
def secure_get_user(db_connection, username):
    """
    SECURE: Uses Parameterized Queries.
    The database driver handles the input safely.
    """
    query = "SELECT * FROM users WHERE username = ?"
    cursor = db_connection.execute(query, (username,))
    return cursor.fetchone()

# --- DEMONSTRATION LOGIC ---
if __name__ == "__main__":
    # 1. Setup a temporary database for the demo
    conn = sqlite3.connect(':memory:')
    conn.execute("CREATE TABLE users (id INTEGER, username TEXT, 
secret_data TEXT)")
    conn.execute("INSERT INTO users VALUES (1, 'admin', 
'TOP_SECRET_PASSWORD_123')")
    
    # 2. The Attack
    attacker_input = "' OR '1'='1"
    print(f"Attacker Input: {attacker_input}\n")

    # 3. Show the Failure
    vuln_result = vulnerable_get_user(conn, attacker_input)
    print(f"[!] Vulnerable Function Result: {vuln_result}")
    print("    Outcome: Attacker bypassed login and saw the first user's 
data!\n")

    # 4. Show the Defense
    secure_result = secure_get_user(conn, attacker_input)
    print(f"[*] Secure Function Result: {secure_result}")
    print("    Outcome: Attack blocked. No user found with that literal 
name.")
