"""Ejecuta un archivo .sql sobre los CSV. Uso: python consultar.py sql/00_prueba.sql"""
import sys
from pathlib import Path

import duckdb

con = duckdb.connect()
for tabla in ("proveedores", "ordenes", "eventos"):
    con.execute(f"CREATE TABLE {tabla} AS SELECT * FROM read_csv('datos/{tabla}.csv')")
con.execute("CREATE VIEW ordenes_limpias AS SELECT DISTINCT * FROM ordenes")
con.execute("CREATE VIEW eventos_limpios AS SELECT DISTINCT * FROM eventos")

for sentencia in duckdb.extract_statements(Path(sys.argv[1]).read_text(encoding="utf-8")):
    resultado = con.execute(sentencia)
    if resultado.description:
        print(resultado.df().to_string(index=False), "\n")
