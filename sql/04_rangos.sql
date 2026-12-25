/*
Enunciado: el gerente quiere ver cada orden con una etiqueta según su monto. 
Muestra el número de orden, el monto y el rango, ordenados por número de orden, solo las primeras 16 filas.

Monto	Rango
Vacío	Sin dato
Mayor que 10000	Alto
De 3000 a 10000	Medio
Menor que 3000	Bajo

*/

SELECT orden_id, monto,
CASE
    WHEN monto IS NULL THEN 'Sin dato'
    WHEN monto > 10000 THEN 'Alto'
    WHEN monto >= 3000 AND monto <= 10000 THEN 'Medio'
    WHEN monto < 3000 THEN 'Bajo'
END AS rango
FROM ordenes
ORDER BY orden_id
LIMIT 16;

