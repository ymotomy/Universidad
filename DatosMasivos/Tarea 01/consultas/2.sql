WITH intervenciones_por_mes AS (
  SELECT
    FORMAT_DATE('%Y-%m', d.FECHA) AS mes,
    par.PARTIDO AS partido_politico,
    COUNT(*) AS intervenciones
  FROM `t1-dm-457615.Tarea1_PDM.participaciones` p
  JOIN `t1-dm-457615.Tarea1_PDM.parlamentarios` par ON p.ID_PARLAMENTARIO = par.ID
  JOIN `t1-dm-457615.Tarea1_PDM.debates` d ON p.ID = d.ID
  GROUP BY mes, partido_politico
),
con_media_movil AS (
  SELECT
    mes,
    partido_politico,
    intervenciones,
    AVG(intervenciones) OVER (
      PARTITION BY partido_politico
      ORDER BY mes
      ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ) AS media_movil_3_meses
  FROM intervenciones_por_mes
)
SELECT *
FROM con_media_movil
ORDER BY partido_politico, mes;
