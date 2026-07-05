# Data That Speaks: Financial Wellness of Young Professionals in Latin America
## Executive Report — Futuro Digital LatAm, 2025

---

### 1. Executive Summary

This survey of 500 young professionals (ages 18–32) across six Latin American countries reveals three central patterns. First, saving is a habit learned with age: those aged 18 to 22 save only **5.7%** of their income, while the 29-to-32 age group saves **15.5%** — nearly triple. Second, housing and food consume more than half of average income (**28.5%** and **23.8%** respectively), leaving little room for discretionary savings, especially in Argentina and Chile, where housing exceeds 32% of income. Third, there are marked economic gaps between countries: median income in Brazil (**$1,458**) is nearly double that of Argentina (**$798**), meaning a single regional program will not be equally relevant across all markets.

Two recommendations carry the greatest potential impact: (1) design an early savings-habit intervention aimed at the 18–25 age group, the largest segment of the sample (57%); and (2) localize program content by country, with dedicated housing-strategy modules in Argentina and Chile.

---

### 2. Methodology

- **Dataset:** 2025 Financial Wellness Survey (Futuro Digital LatAm)
- **Sample:** 500 respondents, 6 countries, ages 18 to 32
- **Collection and processing:** the data was received as a single CSV file with 21 variables per response. Processing was done in Python (pandas) in three stages: initial exploration (`scripts/01_explore.py`), cleaning (`scripts/02_clean.py`), and statistical analysis (`scripts/03_analyse.py`), with visualizations generated in `scripts/04_visualise.py`.

**Data quality — issues found and resolved:**

| Issue | Scope | Resolution |
|---|---|---|
| Inconsistent categories in `industria` | 10 of 500 rows | Standardized into a single category |
| Missing values in `gasto_salud_usd` | 33 rows (6.6%) | Imputed with the median ($45.66 USD) |
| Negative monthly savings | 74 rows (14.8%) | Kept, flagged with `ahorro_negativo` |
| Text with mis-encoded characters | 1,574 values across 8 columns | Normalized to plain ASCII |
| Duplicates and whitespace | 0 found | No action required |

The final clean dataset (500 rows × 22 columns) was saved to `data/latam_finanzas_clean.csv`.

---

### 3. Sample Profile

The sample consists of **500 young professionals** distributed across **6 countries**:

| Country | Respondents | % of sample |
|---|---|---|
| Mexico | 150 | 30.0% |
| Colombia | 80 | 16.0% |
| Argentina | 70 | 14.0% |
| Chile | 70 | 14.0% |
| Brazil | 65 | 13.0% |
| Peru | 65 | 13.0% |

**Age:** the range is 18 to 32 years, with a median age of 25 (mean 24.96, standard deviation 4.2).

| Age group | Respondents | % of sample |
|---|---|---|
| 18–22 | 162 | 32.4% |
| 23–25 | 123 | 24.6% |
| 26–28 | 87 | 17.4% |
| 29–32 | 128 | 25.6% |

**Industry:** led by Finance (66), Technology (57), and Engineering (53), followed by Sales (51), Health (49), Marketing (49), Education (45), Design (45), HR (44), and Retail (41).

**Occupation:** Graphic Designer (56), Engineer (55), Community Manager (52), Project Manager (51), Accountant (50), Financial Analyst (50), Sales Representative (49), Marketing Coordinator (47), HR Specialist (47), Teacher (43).

**Financial products:** **56.8%** have a credit card, **72.4%** have a savings account, **46.8%** report currently having debt.

---

### 4. Findings

#### 4.1 Income differences across countries

| Country | Median | Mean | Min | Max | Std. Dev. |
|---|---|---|---|---|---|
| Brazil | $1,458 | $1,388 | $300 | $2,874 | $592 |
| Chile | $1,246 | $1,245 | $575 | $1,861 | $290 |
| Mexico | $1,067 | $1,042 | $300 | $1,693 | $287 |
| Colombia | $857 | $849 | $405 | $1,363 | $189 |
| Peru | $822 | $818 | $362 | $1,342 | $208 |
| Argentina | $798 | $766 | $373 | $1,343 | $204 |

![Figure 1: Income distribution by country](charts/01_income_by_country.png)

Median monthly income ranges from **$798 USD in Argentina to $1,458 USD in Brazil** — nearly double. Brazil also shows the greatest internal income dispersion (standard deviation of $592), meaning a single curriculum calibrated to one "regional average" will be irrelevant in some markets.

**Concrete recommendation:** localize budgeting examples and thresholds by country, with 3 content tiers (low/mid/high income) specifically for Brazil, piloted with 50 people per tier over 3 months.

**Source:** median monthly income by country (`ingreso_mensual_usd`, grouped by `pais`).

#### 4.2 Relationship between age and savings behavior

| Age group | Average monthly savings | Average savings rate | n |
|---|---|---|---|
| 18–22 | $60.80 | 5.72% | 162 |
| 23–25 | $76.48 | 8.32% | 123 |
| 26–28 | $120.98 | 11.72% | 87 |
| 29–32 | $154.07 | 15.52% | 128 |

![Figure 2: Age vs. monthly savings](charts/02_age_vs_savings.png)

The savings rate nearly triples with age: the 18–22 age group saves only **$61/month (5.7% of income)**, while the 29–32 group saves **$154/month (15.5%)**.

**Concrete recommendation:** launch an 8-week "auto-savings" challenge via app notifications, targeting the 18–25 segment, automatically transferring 5% of each paycheck to savings, piloted with 100 users, with the goal of raising the average savings rate from 5.7% to 8% within 3 months.

**Source:** average monthly savings and savings rate by age group (`ahorro_mensual_usd` / `ingreso_mensual_usd`, grouped by `edad` ranges).

#### 4.3 Where spending is concentrated

| Category | Average % of income |
|---|---|
| Housing | 28.5% |
| Food | 23.8% |
| Transport | 10.1% |
| Entertainment | 8.7% |
| Education | 8.5% |
| Health | 4.9% |

![Figure 3: Average spending breakdown](charts/03_spending_breakdown.png)

Housing (**28.5%**) and food (**23.8%**) together account for more than half of average monthly income. Since these are mostly non-discretionary expenses, generic "spend less" advice will have little effect: the real lever is how these two categories are specifically managed.

**Concrete recommendation:** build the curriculum's first two modules around a shared-housing cost calculator and weekly meal-planning templates, released as downloadable tools within 30 days, with a 40% adoption target among enrolled users.

**Source:** average spending as % of income by category (`gasto_*_usd` / `ingreso_mensual_usd`, full sample).

#### 4.4 Credit card holders vs. non-holders

| Group | Average income | Food spending | Entertainment spending | Average savings |
|---|---|---|---|---|
| With credit card | $1,023 | $258 | $95 | $102 |
| Without credit card | $1,008 | $222 | $81 | $95 |
| % difference | +1.5% | +16.1% | +17.2% | +6.7% |

*(This finding does not have a dedicated chart among the project's 5 visualizations; see the full table in `scripts/03_analyse.py`, section 4.)*

Credit card holders earn only **1.5% more** than non-holders — an almost negligible difference — but spend **16.1% more on food** and **17.2% more on entertainment**. Despite this higher spending, they still save **6.7% more**, indicating that the card changes spending behavior independently of income level.

**Concrete recommendation:** implement a 2-week spending-awareness challenge ("know your leak") in partnership with a budgeting app, targeting 200 credit-card-holding respondents, measuring the reduction in discretionary spending by day 14.

**Source:** mean comparison between `tiene_tarjeta_credito` = "Si" vs. "No" (income, food, entertainment, savings).

#### 4.5 AI tool usage and financial satisfaction

| AI usage group | n | Average satisfaction | Average income |
|---|---|---|---|
| Low (0–3h) | 150 | 2.11 | $776 |
| Medium (4–10h) | 335 | 2.60 | $1,085 |
| High (11h+) | 15 | 3.53 | $1,895 |

Pearson correlation (AI usage hours vs. financial satisfaction): **r = 0.571**

![Figure 4: Financial satisfaction by AI usage](charts/04_satisfaction_by_ai_usage.png)

Users who spend 0–3 hours a week on AI tools report an average financial satisfaction of 2.11 out of 5, while those using them 11+ hours reach 3.53, with a moderate-positive correlation (r=0.571). This matters especially for the lower-income segment (light users earn on average $776/month vs. $1,895/month for heavy users), suggesting that access to these tools is concentrated among those who already have more resources.

**Concrete recommendation:** in partnership with 2-3 employers or first-job programs already represented in the survey, launch a 4-week WhatsApp-based micro-course teaching how to use a free AI budgeting assistant, targeted at the bottom 30% by income, with a measurable goal that at least half report 4+ hours of weekly usage 60 days after course completion.

**Source:** average satisfaction and Pearson correlation between `horas_herramientas_ia_semana` and `satisfaccion_financiera`.

#### 4.6 Housing burden by country

| Country | Housing (% of income) |
|---|---|
| Argentina | 34.1% |
| Chile | 32.6% |
| Mexico | 28.1% |
| Brazil | 26.9% |
| Colombia | 25.4% |
| Peru | 24.6% |

![Figure 5: Housing burden by country](charts/05_housing_burden_by_country.png)

Housing cost as a percentage of income ranges from **24.6% in Peru to 34.1% in Argentina**, with Argentina and Chile exceeding the commonly-cited 30% affordability threshold. In these two countries, housing pressure is a structural constraint: no amount of budgeting skill can fully offset a fixed cost that is already unaffordable.

**Concrete recommendation:** launch a dedicated housing-strategy module (shared housing, rent negotiation, subsidy navigation) first in Argentina and Chile, in partnership with local NGOs, with an initial cohort of 150 participants within 60 days, tracking self-reported housing cost reduction.

**Source:** average housing spend as % of income, by country (`gasto_vivienda_usd` / `ingreso_mensual_usd`).

---

### 5. Recommendations

1. **Prioritize an early savings-habit module for the 18–25 age segment.** This group saves only 5.7%–8.3% of its income compared to 15.5% for the 29–32 group (Finding 4.2), and represents 57% of the sample.

2. **Build the core curriculum around housing and food, not generic spending categories.** These two categories consume more than half of average income (Finding 4.3), making them the highest-impact real lever on participants' finances.

3. **Localize content by country, with a specific housing-strategy module for Argentina and Chile.** Median income varies by nearly double between countries (Finding 4.1), and the housing burden in Argentina (34.1%) and Chile (32.6%) exceeds the 30% affordability threshold (Finding 4.6).

4. **Include a discretionary-spending awareness module for credit card holders.** This group spends 16–17% more on food and entertainment with no significant income difference (Finding 4.4), pointing to a behavioral rather than economic-capacity issue.

5. **Introduce basic literacy in AI budgeting tools, aimed at lower-income participants.** Use of these tools is associated with higher financial satisfaction (r=0.571, Finding 4.5), but adoption appears concentrated in the higher-income segment, leaving an access gap to close.

---

### 6. Conclusion

The data shows a financially active but unevenly prepared population: saving is a muscle that develops with age, not something 18–25 year-olds already have, and fixed housing and food costs — worsened in countries like Argentina and Chile — limit how much financial education alone can achieve. This generation's financial wellbeing depends not only on better individual habits, but on programs that recognize the structural differences between countries, ages, and levels of access to financial tools.
