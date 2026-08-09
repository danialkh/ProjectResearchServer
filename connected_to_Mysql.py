import pymysql
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("ProjectResearchServer")

def get_connection():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="your_password",
        database="your_database_name",
        cursorclass=pymysql.cursors.DictCursor
    )

@mcp.tool()
def query_mysql_database(sql_query: str) -> str:
    """Executes a read-only SQL query on the MySQL database and returns the results."""
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            if not sql_query.strip().upper().startswith("SELECT"):
                return "Error: Only read-only SELECT queries are permitted here."
            cursor.execute(sql_query)
            return f"Results: {cursor.fetchall()}"
    except Exception as e:
        return f"Database error: {str(e)}"
    finally:
        if connection and connection.open:
            connection.close()

@mcp.tool()
def create_table_and_insert(table_name: str, create_table_sql: str, insert_sql: str, insert_params: list) -> str:
    """
    Allows the agent to dynamically create a table if it doesn't exist 
    and insert structured research data or prompt flows into it.
    """
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            # Execute table creation statement
            cursor.execute(create_table_sql)
            # Execute data insertion statement
            cursor.execute(insert_sql, insert_params)
            connection.commit()
            return f"Successfully created/verified table '{table_name}' and inserted data."
    except Exception as e:
        return f"Error executing database update: {str(e)}"
    finally:
        if connection and connection.open:
            connection.close()

if __name__ == "__main__":
    mcp.run()