import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


def get_opencart_connection():
    connection = mysql.connector.connect(
        host=os.environ["OPENCART_DB_HOST"],
        port=int(os.getenv("OPENCART_DB_PORT", "3306")),
        user=os.environ["OPENCART_DB_USER"],
        password=os.environ["OPENCART_DB_PASSWORD"],
        database=os.environ["OPENCART_DB_NAME"],
        connection_timeout=10,
    )

    return connection


def get_order(order_number):
    connection = get_opencart_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                order_id,
                firstname,
                lastname,
                email,
                telephone,
                shipping_firstname,
                shipping_lastname,
                shipping_company,
                shipping_address_1,
                shipping_address_2,
                shipping_city,
                shipping_postcode,
                shipping_zone,
                shipping_country
            FROM oc_order
            WHERE order_id = %s
        """

        cursor.execute(query, (order_number,))
        order = cursor.fetchone()

        return order

    finally:
        cursor.close()
        connection.close()