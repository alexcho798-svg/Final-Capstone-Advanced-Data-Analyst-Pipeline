"""
Country profile script: Argentina

Reads the LatAm financial wellness dataset, filters rows where pais == "Argentina",
and computes summary statistics covering sample size, income, housing burden,
spending breakdown, savings, and AI tool usage.
"""

import pandas as pd

CSV_PATH = r"C:\Users\moni0\OneDrive\Documentos\Midterm II - Claude Code & Agents\data\latam_finanzas_clean.csv"
COUNTRY = "Argentina"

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
    country_df = df[df["pais"] == COUNTRY].copy()

    # 1. Sample size and age range
    n = len(country_df)
    age_min = country_df["edad"].min()
    age_max = country_df["edad"].max()

    # 2. Income stats (USD)
    income = country_df["ingreso_mensual_usd"]
    income_median = income.median()
    income_mean = income.mean()
    income_min = income.min()
    income_max = income.max()
    income_std = income.std()

    # 3. Housing burden: avg of (gasto_vivienda_usd / ingreso_mensual_usd) as %
    housing_burden_pct = (
        country_df["gasto_vivienda_usd"] / country_df["ingreso_mensual_usd"]
    ) * 100
    housing_burden_avg = housing_burden_pct.mean()

    # 4. Spending breakdown: avg % of income per gasto_* column (per-row ratio, then averaged)
    spending_breakdown = {}
    for col in GASTO_COLUMNS:
        pct_series = (country_df[col] / country_df["ingreso_mensual_usd"]) * 100
        spending_breakdown[col] = pct_series.mean()

    # 5. Savings
    avg_savings = country_df["ahorro_mensual_usd"].mean()
    pct_negative_savings = country_df["ahorro_negativo"].mean() * 100

    # 6. AI tools
    avg_ai_hours = country_df["horas_herramientas_ia_semana"].mean()
    avg_satisfaction = country_df["satisfaccion_financiera"].mean()

    # ---- Print results ----
    print(f"=== Country Profile: {COUNTRY} ===\n")

    print("1. Sample size and age range")
    print(f"   n = {n}")
    print(f"   age range = {age_min}-{age_max}\n")

    print("2. Income (USD)")
    print(f"   median = {income_median:.2f}")
    print(f"   mean   = {income_mean:.2f}")
    print(f"   min    = {income_min:.2f}")
    print(f"   max    = {income_max:.2f}")
    print(f"   std    = {income_std:.2f}\n")

    print("3. Housing burden")
    print(f"   avg gasto_vivienda_usd as % of ingreso_mensual_usd = {housing_burden_avg:.2f}%\n")

    print("4. Spending breakdown (avg % of income)")
    for col, pct in spending_breakdown.items():
        print(f"   {col} = {pct:.2f}%")
    print()

    print("5. Savings")
    print(f"   avg ahorro_mensual_usd = {avg_savings:.2f}")
    print(f"   % respondents with negative savings = {pct_negative_savings:.2f}%\n")

    print("6. AI tools")
    print(f"   avg horas_herramientas_ia_semana = {avg_ai_hours:.2f}")
    print(f"   avg satisfaccion_financiera = {avg_satisfaction:.2f}")


if __name__ == "__main__":
    main()
