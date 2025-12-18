import psycopg2

# Connect to the PostgreSQL database
connection = psycopg2.connect(
    host="localhost",
    database="exampledb",
    user="postgres",
    password="yourpassword"
)

cursor = connection.cursor()

# Define the data to be inserted
user_data = [
    ("Bob", 25),
    ("Carol", 40),
    ("David", 35)
]

# Execute a parameterized query to insert multiple rows
query = "INSERT INTO users (name, age) VALUES (%s, %s)"
cursor.executemany(query, user_data)

# Commit the changes and close the connection
connection.commit()
cursor.close()
connection.close()


