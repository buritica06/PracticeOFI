/*
El ejercicio 6 dice: muestra las órdenes que aparecen más de una vez en la tabla ordenes, con cuántas veces aparece cada una.*/

SELECT orden_id , COUNT(*)  
FROM ordenes
GROUP BY orden_id
HAVING COUNT(*) > 1;
