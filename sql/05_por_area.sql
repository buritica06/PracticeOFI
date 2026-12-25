SELECT area,
    Count(*) AS ordenes,
    SUM(monto) AS total,
    AVG(monto) AS promedio
FROM ordenes_limpias
GROUP BY area
ORDER BY total DESC;