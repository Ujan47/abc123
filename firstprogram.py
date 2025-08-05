import sqlite3

conn = sqlite3.connect('mydatabase.db')

cursor = conn.cursor()

#cursor.execute ("INSERT INTO users (username, age, email) VALUES ('Alice', 30,'alice@example.com')")
#cursor.execute("SELECT * FROM users WHERE age > 30")
#rows = cursor.fetchall()
#for row in rows:
 #   print(row)
 
#for update
#cursor.execute("UPDATE users SET age = 47 WHERE username = 'Alice'")
#conn.commit()

cursor.execute("DELETE FROM users WHERE username = 'Bob'")
conn.commit()