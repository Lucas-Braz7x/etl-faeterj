from sqlalchemy import Table, Column, Integer, String
from src.infra.db import engine, metadata
import pandas as pd
import os


def create_table(table_name, column_name, data):
    Table(
        table_name, metadata,
        Column('id', Integer, primary_key=True, autoincrement=True),
        Column(column_name, String)
    )
    metadata.create_all(engine)

    data.to_sql(table_name, engine, if_exists='append', index=False)

    print(f'{len(data)} registros inseridos na tabela {table_name}')