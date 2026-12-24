# Práctica SQL y Python

Datos ficticios de compras: 6 proveedores, 122 filas de órdenes y 606 eventos.

## Cómo ejecutar

```
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python consultar.py sql/00_prueba.sql
python -m pytest
```

`consultar.py` carga las tablas `proveedores`, `ordenes` y `eventos`, y las vistas sin duplicados `ordenes_limpias` y `eventos_limpios`.
`crear_datos.py` vuelve a generar los CSV.

## Supuestos

## Hallazgos

## Qué haría con más tiempo
