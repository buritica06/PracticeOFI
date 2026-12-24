/*Enunciado: contabilidad necesita saber qué órdenes quedaron sin monto registrado. 
Muestra el número de orden, el proveedor y el área de esas órdenes, ordenadas por número de orden.*/

SELECT orden_id, proveedor_id , area
FROM ordenes
WHERE monto IS NULL
ORDER BY orden_id ASC;