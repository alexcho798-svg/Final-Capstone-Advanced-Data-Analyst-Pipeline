# Analysis Report — LatAm Financial Wellness 2025

## Phase 2: Data Cleaning Findings

### 1. `industria` — inconsistencies found

None. The column arrived already standardized with 10 clean unique values:
`Diseno`, `Educacion`, `Finanzas`, `Ingenieria`, `Marketing`, `Recursos Humanos`, `Retail`, `Salud`, `Tecnologia`, `Ventas`.

No spelling variants, mixed capitalizations, or abbreviations were detected. The script's normalization logic (lowercase + accent-stripping + synonym map) ran but produced no changes.

### 2. Missing values in `gasto_salud_usd`

No missing values were found in `gasto_salud_usd` or in any other numeric column. The script's decision rule (fill with median if <10% missing, fill with median with a note if 10–40% missing, leave as NaN if >40% missing) was not triggered for any column.

### 3. Negative savings

**74 out of 500 respondents (14.8%) have a negative `ahorro_mensual_usd`.**

These were not removed. A new boolean column `ahorro_negativo` was added to flag them (`True` = negative savings). Negative savings is a valid financial outcome — it means monthly expenses exceeded income — and removing those rows would bias the analysis.
