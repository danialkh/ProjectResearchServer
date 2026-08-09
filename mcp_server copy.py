import pymysql
from mcp.server.fastmcp import FastMCP

# Initialize the FastMCP server
mcp = FastMCP("ProjectResearchServer")
@mcp.tool()
def query_mysql_database(sql_query: str) -> str:
    """Executes a read-only SQL query on the MySQL database and returns the results."""
    print(f"[MCP Server] Executing MySQL Query: {sql_query}")
    
    connection = None  # Initialize to satisfy Pylance
    try:
        connection = pymysql.connect(
            host="localhost",
            user="root",
            password="your_password",
            database="your_database_name",
            cursorclass=pymysql.cursors.DictCursor
        )
        
        with connection.cursor() as cursor:
            if not sql_query.strip().upper().startswith("SELECT"):
                return "Error: Only read-only SELECT queries are permitted through this tool."
                
            cursor.execute(sql_query)
            result = cursor.fetchall()
            return f"Database query successful. Results: {result}"
            
    except Exception as e:
        return f"Error connecting or querying the MySQL database: {str(e)}"
    finally:
        if connection is not None and connection.open:
            connection.close()