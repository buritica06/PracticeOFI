/* Enunciado: el gerente quiere revisar las compras pequeñas del área de Operaciones.
Muestra el número de orden, el área y el monto de las órdenes de Operaciones
 con monto menor a 3000, ordenadas de menor a mayor.*/ /* */

SELECT orden_id, area , monto
FROM ordenes
WHERE area = 'Operaciones' AND monto < 3000
ORDER BY monto ASC;
