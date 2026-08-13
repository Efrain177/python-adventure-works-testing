import random
import requests
import pyodbc
from models.product_model import ProductModel


def get_db_connection():
    server = 'localhost'
    database = 'AdventureWorks2025'

    conn_str = (
        f"DRIVER={{ODBC Driver 17 for SQL Server}};"
        f"SERVER={server};"
        f"DATABASE={database};"
        f"Trusted_Connection=yes;"
    )
    return pyodbc.connect(conn_str)


def test_product_db_vs_api_comparison():
    # -----------------------------------------------------
    # PASO 1: Query TOP 100 y selección de ID aleatorio
    # -----------------------------------------------------
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT TOP 100 ProductID FROM Production.Product WHERE ListPrice > 0")
        rows = cursor.fetchall()
        product_ids = [row.ProductID for row in rows]

    random_db_product_id = random.choice(product_ids)
    print(f"\n[PASO 1] ID aleatorio obtenido de AdventureWorks: {random_db_product_id}")

    # -----------------------------------------------------
    # PASO 2 & 3: Request al Endpoint con ID Hardcodeado
    # -----------------------------------------------------
    hardcoded_product_id = "01KZYJ7TJVEQC1C7C6QAXGWJ6C"
    api_url = f"https://api.practicesoftwaretesting.com/products/{hardcoded_product_id}"

    response = requests.get(api_url)
    print(f" GET {api_url} -> Status Code: {response.status_code}")

    # -----------------------------------------------------
    # PASO 4: Assertions de la API (Pasan)
    # -----------------------------------------------------
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    api_data = response.json()
    assert "id" in api_data, "Campo 'id' ausente"
    assert "name" in api_data, "Campo 'name' ausente"
    assert "price" in api_data, "Campo 'price' ausente"
    print("[PASO 4] Assertions de la API pasaron correctamente.")

    # -----------------------------------------------------
    # PASO 5: Query a la BD con el ID del Paso 1 y Serializar
    # -----------------------------------------------------
    with get_db_connection() as conn:
        cursor = conn.cursor()
        query = "SELECT ProductID, Name, ProductNumber, ListPrice FROM Production.Product WHERE ProductID = ?"
        cursor.execute(query, random_db_product_id)
        row = cursor.fetchone()

    db_product = ProductModel(
        product_id=row.ProductID,
        name=row.Name,
        product_number=row.ProductNumber,
        list_price=row.ListPrice
    )
    print(f"Registro BD serializado a Class Model: {db_product}")

    # -----------------------------------------------------
    # PASO 6: Validación BD vs API
    # -----------------------------------------------------
    print("\nComparando datos de BD vs API...")
    assert db_product.name == api_data["name"], (
        f"DISCREPANCIA: BD Name '{db_product.name}' != API Name '{api_data['name']}'"
    )