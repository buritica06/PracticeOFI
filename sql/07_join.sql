SELECT p.nombre,
   COUNT(*) AS ordenes,
   SUM(o.monto) AS total,

FROM ordenes_limpias o
JOIN proveedores p ON p.proveedor_id = o.proveedor_id
GROUP BY p.nombre
ORDER BY total DESC;

SELECT p.nombre,
    COUNT ((*) AS ordenes,
    SUM(o.monto) AS total,
FROM ordenes_limpias o
JOIN proveedores p ON p.proveedor_id = o.proveedor_id
GROUP BY p.nombre
ORDER BY total DESC;