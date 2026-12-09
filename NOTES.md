# Notes

**What broke:** (1) normalize_city looked up CITY_ALIASES with the original casing, so "Bangalore" missed the lowercase key. (2) min_years took the last number in a range, so "0-2 yrs" counted as 2 and real freshers were dropped. (3) dedupe compared exact text, so "Pune"/"pune" and "Data Analyst"/"DATA ANALYST" counted as different posts.

**What I changed:** lower-cased the alias lookup; min_years now takes the first number; the dedupe key is lower-cased and uses normalize_city, so Gurgaon/Gurugram also match. Added search() (city, title substring, fresher_only, newest first) and GET /jobs?city=&q= in app.py (Flask).

**Threw away:** nothing important. I did not strip utm_source from URLs, since the dedupe key doesn't use the URL.

**Limits:** not deployed. No pagination. Tested on the 325 sample posts only.