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
def query_mysql_database22(sql_query: str) -> str:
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
def create_table_if_not_exists(table_name: str, create_table_sql: str) -> str:
    """
    Checks if a table exists or creates it using the provided CREATE TABLE SQL statement 
    if it does not already exist.
    """
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(create_table_sql)
            connection.commit()
            return f"Table '{table_name}' verified or created successfully."
    except Exception as e:
        return f"Error creating table: {str(e)}"
    finally:
        if connection and connection.open:
            connection.close()

@mcp.tool()
def insert_into_table(table_name: str, insert_sql: str, insert_params: list) -> str:
    """
    Inserts data into an existing database table using the provided INSERT SQL statement and parameters.
    """
    connection = None
    try:
        connection = get_connection()
        with connection.cursor() as cursor:
            cursor.execute(insert_sql, insert_params)
            connection.commit()
            return f"Successfully inserted data into table '{table_name}'."
    except Exception as e:
        return f"Error inserting data: {str(e)}"
    finally:
        if connection and connection.open:
            connection.close()

if __name__ == "__main__":
    mcp.run()