
SELECT orden_id, area, monto
FROM ordenes
WHERE area = 'TI' AND monto > 10000
ORDER BY monto DESC;
