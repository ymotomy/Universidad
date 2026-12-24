WITH keywords_mes AS (
  SELECT
    par.PARTIDO AS partido_politico,
    TRIM(REPLACE(REPLACE(keyword, '"', ''), ']', '')) AS keyword,
    COUNT(*) AS frecuencia
  FROM `t1-dm-457615.Tarea1_PDM.participaciones` p
  JOIN `t1-dm-457615.Tarea1_PDM.parlamentarios` par ON p.ID_PARLAMENTARIO = par.ID
  JOIN `t1-dm-457615.Tarea1_PDM.debates` d ON p.ID = d.ID
  JOIN `t1-dm-457615.Tarea1_PDM.keywords` k ON p.ID = k.ID_PARTICIPACION,
    UNNEST(JSON_EXTRACT_ARRAY(k.KEYWORDS)) AS keyword
  WHERE FORMAT_DATE('%Y-%m', d.FECHA) = '2023-04'  -- puedes cambiar el mes acá
  GROUP BY partido_politico, keyword
),
ranked_keywords AS (
  SELECT
    partido_politico,
    keyword,
    frecuencia,
    RANK() OVER (
      PARTITION BY partido_politico
      ORDER BY frecuencia DESC
    ) AS posicion
  FROM keywords_mes
)
SELECT *
FROM ranked_keywords
WHERE posicion <= 3
ORDER BY partido_politico, posicion;
