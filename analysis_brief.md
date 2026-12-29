# Employee Engagement, Satisfaction, and Burnout Diagnostic Analysis

## Executive summary

This exploratory analysis uses the 1,470-row employee dataset in `data/Palo Alto Networks.csv`. Mean engagement is **68.1/100** using a four-dimension composite. **353 employees (24.0%)** score below the dashboard's default 60-point review threshold. The operational burnout screen flags **126 employees (8.6%)** as high signal because both overtime and low work-life balance are present; a further 588 (40.0%) have one of those signals. These are aggregate screening indicators for earlier review, not diagnoses or individual predictions.

The largest department by count among the high-signal group is Research & Development (85), followed by Sales (39) and Human Resources (2). These raw counts should be read alongside department size. The average work-life balance rating is **2.76/4**. Engagement averages 69.1 among employees recorded as staying and 62.8 among those recorded as leaving. That descriptive gap is contextual and cannot show that engagement caused attrition.

## Data and method

The source contains 1,470 rows and 31 fields, with no missing values observed in the supplied CSV. It includes ordinal satisfaction ratings on 1–4 scales, overtime, travel, role, department, tenure, and an attrition flag. Ratings outside 1–4 are treated as missing by the dashboard and excluded from the relevant calculation.

- **Engagement index:** arithmetic mean of JobInvolvement, JobSatisfaction, EnvironmentSatisfaction, and RelationshipSatisfaction, divided by 4 and multiplied by 100.
- **Burnout risk score:** one point for OverTime = Yes and one for WorkLifeBalance ≤ 2. Score 0 = Low, 1 = Medium, 2 = High.
- **Work-life balance index:** WorkLifeBalance / 4 × 100.
- **Satisfaction stability:** 100 minus within-row standard deviation across the four ordinal dimensions, scaled against a 1.5-point spread and clipped to 0–100.
- **Workload stress indicator:** equal-weight combination of frequent travel and overtime signals, scaled to 0–100.

The engagement threshold of 60 is a dashboard default for review and is adjustable. The high-risk label is an operational rule defined for this analysis; it is not a validated clinical burnout assessment.

## Findings and interpretation

1. **Engagement has room for targeted review.** The mean composite is 68.1 and 24.0% fall below 60. Department means are close (approximately 67.7–68.3), so the aggregate department average alone does not identify a large gap. Role and career-stage views can reveal smaller segments, but should be checked against their sample sizes.
2. **Overtime and low balance co-occur for a meaningful minority.** 28.3% work overtime and 28.8% report work-life balance at 1 or 2. 8.6% meet both conditions. The rule highlights workload and recovery context for discussion; it does not establish burnout.
3. **Attrition is associated with lower engagement in this snapshot.** Mean engagement is 6.3 points lower among employees with Attrition = 1. This is a retrospective descriptive comparison and should not be used as a causal claim or individual risk score.
4. **Use subgroup patterns as prompts, not verdicts.** Differences by role, job level, commute, travel, and tenure can reflect team composition or unmeasured factors. Review counts, distributions, and employee feedback before selecting an intervention.

## Recommendations

- Start with confidential listening sessions in segments where low engagement and high burnout-signal rates overlap; ask about workload, scheduling, manager support, role clarity, and recovery time.
- Review overtime expectations and staffing coverage with teams reporting frequent overtime and low balance. Track changes in both indicators over repeated periods.
- Offer role and career conversations where low engagement overlaps with long time in role or delayed promotion, without treating tenure alone as evidence of stagnation.
- Monitor aggregate engagement dimensions, work-life balance, overtime, and travel intensity consistently. Set a review cadence and compare like-for-like groups.
- Protect privacy by reporting only sufficiently sized aggregate groups and avoiding individual employment decisions based on these scores.

## Limitations

This is a single cross-sectional dataset with no time history, employee identifier, manager field, or intervention outcomes. It cannot establish early-warning lead time, causality, or whether a recommended action works. The provided files use a Palo Alto Networks label, but the data alone cannot verify organizational provenance. Results should be treated as analysis of the supplied dataset, not validated company-wide estimates. The dashboard's aggregate segment panel cannot create employee-level alerts.

## Dashboard

Run `streamlit run app.py` from the project directory. The dashboard supports department, role, overtime, engagement threshold, and tenure filters; it includes engagement health, burnout/workload, career-stage, aggregate manager action, and contextual attrition views.
