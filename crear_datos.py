"""Genera los datos de práctica (ficticios). Uso: python crear_datos.py"""
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(28)
DATOS = Path(__file__).parent / "datos"
DATOS.mkdir(exist_ok=True)

proveedores = [
    ("PR1", "Aceros del Caribe", "Barranquilla", "Materiales"),
    ("PR2", "Lubricantes Norte", "Cartagena", "Insumos"),
    ("PR3", "TecnoRed", "Bogotá", "Tecnología"),
    ("PR4", "Servicios Andinos", "Medellín", "Servicios"),
    ("PR5", "Rodamientos JM", "Barranquilla", "Materiales"),
    ("PR6", "Papelería Central", "Cali", "Insumos"),
]
areas = ["Mantenimiento", "TI", "Operaciones", "Administración"]


def dias(minimo, maximo):
    return timedelta(hours=int(24 * (minimo + random.random() * (maximo - minimo))))


ordenes, eventos = [], []
for i in range(1, 121):
    oid = f"OC{i:03d}"
    prov = "PR9" if i == 77 else f"PR{1 + int(random.random() * 5)}"
    area = areas[int(random.random() * 4)]
    monto = round(200 + random.random() ** 2 * 20000, 2)
    creada = datetime(2026, 7, 1, 8) + timedelta(days=i - 1) + dias(0, 0.4)
    prometida = creada + timedelta(days=10)
    entrega = creada + dias(5, 18 if prov == "PR4" else 12)
    ordenes.append([oid, prov, area, creada.date(), prometida.date(), entrega.date(),
                    "" if i in (15, 48, 90) else monto])

    pasos = [("Crear orden", creada, "Ana")]
    t = creada + (dias(3, 8) if monto > 10000 else dias(0.5, 2))
    pasos.append(("Aprobar orden", t, "Luis" if monto > 10000 else "Sofía"))
    if random.random() < 0.15:
        t += dias(1, 4)
        pasos.append(("Aprobar orden", t, "Luis"))
    t = max(t, entrega) + dias(0.1, 1)
    pasos.append(("Recibir mercancía", t, "Bodega"))
    if random.random() < 0.10:
        pasos.append(("Recibir factura", creada - dias(1, 3), "Sistema"))
    else:
        t += dias(0.5, 4)
        pasos.append(("Recibir factura", t, "Sistema"))
    if i <= 108:
        t += dias(8, 25)
        pasos.append(("Pagar factura", t, "Marta"))
    eventos += [[oid, a, f.strftime("%Y-%m-%d %H:%M:%S"), r] for a, f, r in pasos]

ordenes += [ordenes[9], ordenes[59]]     # filas duplicadas
eventos += [eventos[20], eventos[200]]   # eventos duplicados


def guardar(nombre, encabezado, filas):
    with open(DATOS / nombre, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(encabezado)
        w.writerows(filas)


guardar("proveedores.csv", ["proveedor_id", "nombre", "ciudad", "categoria"], proveedores)
guardar("ordenes.csv", ["orden_id", "proveedor_id", "area", "fecha_orden",
                        "fecha_prometida", "fecha_entrega", "monto"], ordenes)
guardar("eventos.csv", ["caso_id", "actividad", "fecha", "recurso"], eventos)
print(f"{len(proveedores)} proveedores, {len(ordenes)} órdenes, {len(eventos)} eventos")
