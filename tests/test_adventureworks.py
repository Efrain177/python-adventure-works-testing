import pyodbc
from models import PersonModel
def get_adventureworks_persons(limit = 5):
    server = 'localhost'
    database = 'AdventureWorks2025'

    conn_str = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"Trusted_Connection=yes;"
    )

    persons = []

    try:
        with pyodbc.connect(conn_str) as conn:
            cursor = conn.cursor()
            query = f"SELECT TOP {limit} BusinessEntityId, FirstName, LastName FROM Person.Person"
            cursor.execute(query)

            for row in cursor.fetchall():
                person = PersonModel(
                    row.BusinessEntityId,
                    row.FirstName,
                    row.LastName
                )
                persons.append(person)
    except Exception as e:
        print(f"Error al conectar con SQL Server: {e}")
    return persons


def test_get_persons_class_model():
    length = 10
    results = get_adventureworks_persons(length)

    assert len(results) == length, f"Se esperaban {length} registros"
    assert isinstance(results[0], PersonModel), "El resultado no es un Class Model"

    print("\n--- REGISTROS MAPEADOS A CLASS MODEL")
    for person in results:
        print(person)

