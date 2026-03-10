import os
from dotenv import load_dotenv
from smolagents import CodeAgent
from smolagents import tool
from smolagents import LiteLLMModel
from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    Float,
    insert,
    inspect,
    text
)   

load_dotenv()

engine = create_engine("sqlite:///:memory:")

metadata_obj = MetaData()

def insert_rows_into_table(table_name, rows, engine=engine):
    for row in rows:
        stmt = insert(table_name).values(**row)
        with engine.begin() as conn:
            conn.execute(stmt)
table_name = "reciepts"
reciepts = Table(
    table_name,
    metadata_obj,
    Column("reciept_id", Integer, primary_key=True),
    Column("customer_name", String(16), primary_key=True),
    Column("price", Float),
    Column("tip", Float),
)

metadata_obj.create_all(engine)

rows = [
    {"reciept_id": 1, "customer_name": "John Doe", "price": 100, "tip": 10},
    {"reciept_id": 2, "customer_name": "Jane Doe", "price": 200, "tip": 20},
    {"reciept_id": 3, "customer_name": "John Smith", "price": 300, "tip": 30},
    {"reciept_id": 4, "customer_name": "Jane Smith", "price": 400, "tip": 40},
]

insert_rows_into_table(reciepts, rows)

inspector = inspect(engine)
columns_info = [(c["name"], c["type"]) for c in inspector.get_columns(table_name)]

table_description = "Columns:\n" + "\n".join([f"{c[0]}: {c[1]}" for c in columns_info])
print(table_description)

@tool
def sql_engine(query: str) -> str:
    """
    Allows you to perform SQL queries on the table. Returns a string representation of the result.
    The table is named 'receipts'. Its description is as follows:
        Columns:
        - receipt_id: INTEGER
        - customer_name: VARCHAR(16)
        - price: FLOAT
        - tip: FLOAT

    Args:
        query: The query to perform. This should be correct SQL.
    """
    output = ""
    with engine.connect() as conn:
        result = conn.execute(text(query))
        for row in result:
            output += str(row) + "\n"
        return output


agent = CodeAgent(
    tools=[sql_engine],
    model=LiteLLMModel(
        model="anthropic/claude-3-5-sonnet-latest",
        api_key=os.getenv("ANTHROPIC_API_KEY"),
    ),
)

agent.run("Which waiter got more total money from tips?")










