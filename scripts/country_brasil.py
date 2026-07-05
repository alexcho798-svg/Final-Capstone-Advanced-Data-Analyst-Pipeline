"""Generate a financial profile for Brasil from data/latam_finanzas_clean.csv."""

import pandas as pd

CSV_PATH = r"C:\Users\moni0\OneDrive\Documentos\Midterm II - Claude Code & Agents\data\latam_finanzas_clean.csv"
COUNTRY = "Brasil"

GASTO_COLUMNS = [
    "gasto_vivienda_usd",
    "gasto_alimentacion_usd",
    "gasto_transporte_usd",
    "gasto_entretenimiento_usd",
    "gasto_educacion_usd",
    "gasto_salud_usd",
]


def main():
    df = pd.read_csv(CSV_PATH)
    sub = df[df["pais"] == COUNTRY].copy()

    n = len(sub)
    age_min, age_max = sub["edad"].min(), sub["edad"].max()

    income = sub["ingreso_mensual_usd"]
    housing_pct = (sub["gasto_vivienda_usd"] / sub["ingreso_mensual_usd"] * 100).mean()

    spend_pct = {
        col: (sub[col] / sub["ingreso_mensual_usd"] * 100).mean() for col in GASTO_COLUMNS
    }

    avg_savings = sub["ahorro_mensual_usd"].mean()

    # Method 1: compute directly from ahorro_mensual_usd < 0
    pct_negative_computed = (sub["ahorro_mensual_usd"] < 0).mean() * 100

    # Method 2: use the existing ahorro_negativo flag column
    # Normalize in case it's stored as boolean, string "True"/"False", or 0/1
    flag = sub["ahorro_negativo"]
    if flag.dtype == object:
        flag_bool = flag.astype(str).str.strip().str.lower().isin(["true", "1", "si", "yes"])
    else:
        flag_bool = flag.astype(bool)
    pct_negative_flag = flag_bool.mean() * 100

    consistent = abs(pct_negative_computed - pct_negative_flag) < 1e-6

    avg_ai_hours = sub["horas_herramientas_ia_semana"].mean()
    avg_satisfaction = sub["satisfaccion_financiera"].mean()

    lines = []
    lines.append(f"## Pais: {COUNTRY}\n")

    lines.append("### 1. Sample size and age range")
    lines.append(f"- Respondents (n): {n}")
    lines.append(f"- Age range: {age_min} - {age_max} years\n")

    lines.append("### 2. Income (ingreso_mensual_usd, USD)")
    lines.append(f"- Median: {income.median():,.2f}")
    lines.append(f"- Mean: {income.mean():,.2f}")
    lines.append(f"- Min: {income.min():,.2f}")
    lines.append(f"- Max: {income.max():,.2f}")
    lines.append(f"- Standard deviation: {income.std():,.2f}\n")

    lines.append("### 3. Housing burden")
    lines.append(f"- Average gasto_vivienda_usd as % of ingreso_mensual_usd: {housing_pct:.1f}%\n")

    lines.append("### 4. Spending breakdown (average % of income)")
    for col, pct in spend_pct.items():
        label = col.replace("gasto_", "").replace("_usd", "")
        lines.append(f"- {label}: {pct:.1f}%")
    lines.append("")

    lines.append("### 5. Savings")
    lines.append(f"- Average ahorro_mensual_usd: {avg_savings:,.2f}")
    lines.append(f"- % with negative savings (computed, ahorro_mensual_usd < 0): {pct_negative_computed:.1f}%")
    lines.append(f"- % with negative savings (per ahorro_negativo flag column): {pct_negative_flag:.1f}%")
    lines.append(f"- Consistent between the two methods: {'Yes' if consistent else 'No'}\n")

    lines.append("### 6. AI tools")
    lines.append(f"- Average horas_herramientas_ia_semana: {avg_ai_hours:.1f}")
    lines.append(f"- Average satisfaccion_financiera: {avg_satisfaction:.2f}")

    output = "\n".join(lines)
    print(output)


if __name__ == "__main__":
    main()
