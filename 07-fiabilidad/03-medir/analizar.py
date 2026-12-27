import duckdb

consulta = """
SELECT
    variante,
    count(*) AS intentos,
    sum(CASE WHEN verificado THEN 1 ELSE 0 END) AS aciertos,
    round(
        sum(CASE WHEN verificado THEN 1 ELSE 0 END)::DOUBLE / count(*),
        2
    ) AS tasa_acierto,
    CASE
        WHEN count(coste_usd) = count(*) THEN round(
            sum(coste_usd) /
            nullif(sum(CASE WHEN verificado THEN 1 ELSE 0 END), 0),
            6
        )
        ELSE NULL
    END AS coste_por_acierto_usd,
    round(median(segundos), 2) AS duracion_mediana_s,
    round(max(segundos), 2) AS ejecucion_mas_larga_s
FROM read_json_auto('metricas.jsonl')
GROUP BY variante
ORDER BY variante
"""

print("variante | intentos | aciertos | tasa | USD/acierto | mediana s | máximo s")
for fila in duckdb.sql(consulta).fetchall():
    coste = f"${fila[4]:.6f}" if fila[4] is not None else "no calculable"
    print(
        f"{fila[0]} | {fila[1]} | {fila[2]} | {fila[3]:.2f} | {coste} | "
        f"{fila[5]:.2f} | {fila[6]:.2f}"
    )
