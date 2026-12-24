import os
import pymysql

from mcp.server.mcpserver import MCPServer

mcp = MCPServer("customer-db")


def get_connection():
    return pymysql.connect(
        host=os.getenv("CUSTOMER_DB_HOST", "mysql.default.svc.cluster.local"),
        port=int(os.getenv("CUSTOMER_DB_PORT", "3306")),
        user=os.getenv("CUSTOMER_DB_USER", "stud01"),
        password=os.getenv("CUSTOMER_DB_PASSWORD", "stud01"),
        database=os.getenv("CUSTOMER_DB_NAME", "stud01"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor
    )


@mcp.tool()
def get_customer_info(customer_id: str) -> dict:
    """
    Retrieve basic customer information by customer ID.
    Return the customer name, grade, region, and address.
    """

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            sql = """
            SELECT
                customer_id,
                customer_name,
                grade,
                region,
                address
            FROM customer
            WHERE customer_id = %s
            """

            cursor.execute(sql, (customer_id,))
            result = cursor.fetchone()

            if result is None:
                return {
                    "found": False,
                    "customer_id": customer_id
                }

            return {
                "found": True,
                **result
            }

    finally:
        conn.close()


@mcp.tool()
def search_customer(customer_name: str) -> list:
    """
    Search for customers by customer name.
    Include the customer name, grade, region,
    and address in the search results.
    """

    conn = get_connection()

    try:
        with conn.cursor() as cursor:

            sql = """
            SELECT
                customer_id,
                customer_name,
                grade,
                region,
                address
            FROM customer
            WHERE customer_name LIKE %s
            LIMIT 20
            """

            cursor.execute(
                sql,
                (f"%{customer_name}%",)
            )

            return cursor.fetchall()

    finally:
        conn.close()


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="0.0.0.0",
        port=8000,
        stateless_http=True,
        json_response=True
    )