import sqlite3

conn = sqlite3.connect("travelmatebot.db")
cursor = conn.cursor()

print("Таблицы:")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
for row in cursor.fetchall():
    print(row[0])

print("\nПользователи:")
cursor.execute("SELECT * FROM users;")
for row in cursor.fetchall():
    print(row)


print("\nКатегории:")
cursor.execute("SELECT * FROM categories;")
for row in cursor.fetchall():
    print(row)



conn.close()