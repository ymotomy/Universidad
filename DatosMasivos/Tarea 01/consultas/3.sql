WITH keywords_por_trimestre AS (
  SELECT
    CAST(EXTRACT(YEAR FROM d.FECHA) AS STRING) || '-Q' || CAST(EXTRACT(QUARTER FROM d.FECHA) AS STRING) AS trimestre,
    par.PARTIDO AS partido_politico,
    TRIM(REPLACE(REPLACE(keyword, '"', ''), ']', '')) AS keyword,
    COUNT(*) AS frecuencia
  FROM `t1-dm-457615.Tarea1_PDM.participaciones` p
  JOIN `t1-dm-457615.Tarea1_PDM.parlamentarios` par ON p.ID_PARLAMENTARIO = par.ID
  JOIN `t1-dm-457615.Tarea1_PDM.debates` d ON p.ID = d.ID
  JOIN `t1-dm-457615.Tarea1_PDM.keywords` k ON p.ID = k.ID_PARTICIPACION,
    UNNEST(JSON_EXTRACT_ARRAY(k.KEYWORDS)) AS keyword
  GROUP BY trimestre, partido_politico, keyword
),
ranked_keywords AS (
  SELECT
    trimestre,
    partido_politico,
    keyword,
    frecuencia,
    RANK() OVER (
      PARTITION BY trimestre, partido_politico
      ORDER BY frecuencia DESC
    ) AS posicion
  FROM keywords_por_trimestre
)
SELECT *
FROM ranked_keywords
WHERE posicion = 1
ORDER BY trimestre, partido_politico;
