-- muestra las órdenes cuyo proveedor no existe en la tabla de proveedores, con su orden_id y su proveedor_id.

SELECT o.orden_id, o.proveedor_id
FROM ordenes_limpias o
LEFT JOIN proveedores p ON p.proveedor_id = o.proveedor_id 
WHERE p.proveedor_id IS NULL;