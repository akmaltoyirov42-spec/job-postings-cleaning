# job postings data cleaning

a data cleaning project with **pandas + numpy** on messy job-postings data. the interesting parts here aren't just missing values — the `salary` column is written about ten different ways, `skills` is one big comma-string, and `job_type` has the same category written five ways. so this one leans on **regex** and some text wrangling, not just `dropna()`.

## the mess i started with

- duplicate postings (same job listed twice with a different `job_id`)
- `salary` as text: `$50k-70k`, `60000`, `$40,000`, `50k`, `negotiable`, blank
- `skills` as one string with mixed separators (`,`, `;`, ` , `)
- `job_type` written every which way: `full time`, `Full-time`, `FULL-TIME`
- `experience` as free text: `2 years`, `3+ yrs`, `entry level`, `no experience`
- messy casing/whitespace in titles, companies, cities

## what i did

1. **deduped properly** — couldn't use plain `drop_duplicates()` because `job_id` is always unique, so i checked duplicates on every *other* column (after normalizing the text)
2. **cleaned text** columns (strip + title case)
3. **normalized job_type** into 4 clean categories with a keyword function
4. **parsed salary** with regex → `salary_min`, `salary_max`, `salary_avg` (handles `k` = thousands, ranges, and `negotiable` → NaN)
5. **split skills** into a real list, then used `explode()` to find the most in-demand ones
6. **extracted years** of experience from the free text (entry-level → 0)

ends with the top requested skills and average salary per job type, and saves a clean csv.

## a couple of techniques worth noting

- `df.apply(parse_salary)` returning a `pd.Series` to make **two columns at once** (min + max)
- `Series.explode()` to turn the list-of-skills column into one row per skill, so `value_counts()` just works

## run it

```bash
git clone https://github.com/akmaltoyirov42-spec/job-postings-cleaning.git
cd job-postings-cleaning
pip install -r requirements.txt

python data/generate.py     # makes the messy csv (seeded, reproducible)
jupyter notebook cleaning.ipynb
```

## what's next

- standardize messy skill names (`git`/`Git`, `scikit-learn`/`sklearn`) so they don't double-count
- one-hot encode the top skills into columns for a future "salary predictor" model
- pull seniority (junior/mid/senior) out of the job titles
