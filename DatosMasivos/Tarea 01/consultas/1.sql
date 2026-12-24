WITH temas_por_mes AS (
  SELECT
    FORMAT_DATE('%Y-%m', d.FECHA) AS mes,
    TRIM(REPLACE(REPLACE(keyword, '"', ''), ']', '')) AS keyword,
    COUNT(*) AS cantidad
  FROM
    `t1-dm-457615.Tarea1_PDM.participaciones` p
  JOIN `t1-dm-457615.Tarea1_PDM.debates` d ON p.ID = d.ID
  JOIN `t1-dm-457615.Tarea1_PDM.keywords` k ON p.ID = k.ID_PARTICIPACION,
    UNNEST(JSON_EXTRACT_ARRAY(k.KEYWORDS)) AS keyword
  GROUP BY mes, keyword
),
temas_ranked AS (
  SELECT
    mes,
    keyword,
    cantidad,
    RANK() OVER (PARTITION BY mes ORDER BY cantidad DESC) AS posicion
  FROM temas_por_mes
)
SELECT *
FROM temas_ranked
WHERE posicion = 1
ORDER BY mes;
