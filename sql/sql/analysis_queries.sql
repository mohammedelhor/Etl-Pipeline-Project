CREATE VIEW  `stroke-data-project.stroke_dataset.vw_stroke_kpi`AS
# query 1
SELECT*
FROM `stroke-data-project.stroke_dataset.stroke_data`
LIMIT 10;
# QUERY 2
SELECT COUNT(*) AS total_patients,
SUM(CASE WHEN stroke = 1 THEN 1 ELSE 0 END) AS stroke_cases,
ROUND(AVG(age), 2) AS avg_age
FROM `stroke-data-project.stroke_dataset.stroke_data`;
# QUERY 3 عدد المصابين بالسكتة الدماغية
SELECT COUNT(*) AS stroke_cases
FROM `stroke-data-project.stroke_dataset.stroke_data`
WHERE stroke = 1;
# Query 4 — متوسط الأعمار
SELECT avg(age) AS average_age
FROM `stroke-data-project.stroke_dataset.stroke_data`;
# Query 5 —  عدد الذكور والإناث
SELECT gender,count(*) AS total,
SUM(CASE WHEN stroke = 1 THEN 1 ELSE 0 END) AS stroke_cases,
ROUND(SUM(CASE WHEN stroke = 1 THEN 1 ELSE 0 END) / COUNT(*) * 100,2) AS stroke_rate
FROM `stroke-data-project.stroke_dataset.stroke_data`
GROUP BY gender;
# Query 6 — متوسط الجلوكوز حسب الإصابة
SELECT
    stroke,
    AVG (avg_glucose_level) AS avg_glucose
FROM `stroke-data-project.stroke_dataset.stroke_data`
GROUP BY stroke;
# Query 7 — أكثر الفئات عرضة للإصابة
SELECT
   work_type,
   count(*) AS stroke_cases
FROM `stroke-data-project.stroke_dataset.stroke_data`
where stroke = 1
GROUP BY work_type
ORDER BY stroke_cases DESC;
# Query 8 — أعلى 10 أعمار للمصابين
SELECT age, gender, bmi
FROM `stroke-data-project.stroke_dataset.stroke_data`
WHERE stroke = 1
ORDER BY age DESC
LIMIT 10;
# Query 9 — نسبة الإصابة حسب الجنس
SELECT
   gender,
   count(*) AS total_cases
FROM `stroke-data-project.stroke_dataset.stroke_data`
WHERE stroke = 1
GROUP BY gender
ORDER BY total_cases DESC;
# Query 10 — متوسط العمر للمصابين وغير المصابين
SELECT
   Stroke,
   ROUND(AVG(age),2) AS avg_age
   FROM `stroke-data-project.stroke_dataset.stroke_data`
  GROUP BY stroke;

# حساب معدل الإصابة حسب الفئة العمرية
SELECT
    CASE
    WHEN age < 20 THEN 'Under cases'
    WHEN age BETWEEN 20 AND 40 THEN '20-40'
    WHEN age BETWEEN 41 AND 60 THEN '41-60'
    ELSE '60+'
  END AS age_group,
  COUNT(*) AS total_people,
  SUM (case WHEN stroke = 1 then 1 ELSE 0 END) AS stroke_cases
FROM `stroke-data-project.stroke_dataset.stroke_data`
GROUP BY age_group
ORDER BY total_people DESC;
# Query 11 — BMI أعلي للمصابين
SELECT
   gender,
   age,
   bmi
   FROM `stroke-data-project.stroke_dataset.stroke_data`
   WHERE stroke = 1
   ORDER BY bmi DESC
   LIMIT 10;
# Query 12 — عدد الإصابات حسب نوع العمل
SELECT
   work_type,
   COUNT(*) AS stroke_cases
   FROM `stroke-data-project.stroke_dataset.stroke_data`
   WHERE stroke = 1
   GROUP BY work_type
   ORDER BY stroke_cases DESC;

# Query 13 — تحليل التدخين والإصابة
SELECT 
    smoking_status,
    COUNT(*) AS total_cases
FROM `stroke-data-project.stroke_dataset.stroke_data`
WHERE stroke = 1
GROUP BY smoking_status
ORDER BY total_cases DESC;

# Query 14 — أعلى متوسط جلوكوز للمصابين
SELECT 
    ROUND(AVG(avg_glucose_level),2) AS avg_glucose
FROM `stroke-data-project.stroke_dataset.stroke_data`
WHERE stroke = 1;
