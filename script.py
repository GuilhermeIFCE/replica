import mysql.connector
from mysql.connector import Error
from faker import Faker

fake = Faker('pt_BR')

DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'root',
    'database': 'testedb'
}

def connect():
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        if conn.is_connected():
            print("Connected to DB")
            return conn
    except Error as e:
        print("Can't connect to DB... ", e)
        return None

def fake_info_gen():
    return (
        fake.name(),
        fake.unique.email()
    )

def insert_data(connect, qtt):
    cursor = connect.cursor()

    sql = """
        INSERT INTO cadastro(nome, email) VALUES(%s, %s)
    """

    data = [fake_info_gen() for _ in range(qtt)]
    cursor.executemany(sql, data)
    connect.commit()
    print("Insert data successfully")
    cursor.close()

def main():
    conn = connect()
    if conn:
        insert_data(conn, 1000)
        conn.close()
        print("Connection closed!")

if __name__ == "__main__":
    main()