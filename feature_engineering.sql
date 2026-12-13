WITH base_metrics AS (
    SELECT
        meter_id,
        SUM(kwh) AS total_kwh,
        AVG(kwh) AS avg_kwh_per_reading,
        -- 1. ไฟช่วง Peak (09:00 - 21:59 น.)
        SUM(CASE WHEN EXTRACT(HOUR FROM timestamp) BETWEEN 9 AND 21 THEN kwh ELSE 0 END) AS peak_kwh,
        -- 2. ไฟช่วง Off-Peak (22:00 - 08:59 น.)
        SUM(CASE WHEN EXTRACT(HOUR FROM timestamp) NOT BETWEEN 9 AND 21 THEN kwh ELSE 0 END) AS offpeak_kwh,
        -- 3. ไฟช่วงดึกสงัด (00:00 - 05:59 น.)
        SUM(CASE WHEN EXTRACT(HOUR FROM timestamp) BETWEEN 0 AND 5 THEN kwh ELSE 0 END) AS midnight_kwh,
        -- 4. ค่าเฉลี่ยไฟวันเสาร์-อาทิตย์ (ISODOW 6 และ 7)
        AVG(CASE WHEN EXTRACT(ISODOW FROM timestamp) IN (6, 7) THEN kwh END) AS weekend_avg_kwh,
        -- 5. ค่าเฉลี่ยไฟวันจันทร์-ศุกร์ (ISODOW 1 ถึง 5)
        AVG(CASE WHEN EXTRACT(ISODOW FROM timestamp) BETWEEN 1 AND 5 THEN kwh END) AS weekday_avg_kwh
    FROM hourly_usage
    GROUP BY meter_id
)
SELECT
    meter_id,
    ROUND(total_kwh, 2) AS total_kwh,
    ROUND(avg_kwh_per_reading, 4) AS avg_kwh_per_reading,
    ROUND(peak_kwh / NULLIF(offpeak_kwh, 0), 3) AS peak_to_offpeak_ratio,
    ROUND(midnight_kwh / NULLIF(total_kwh, 0), 3) AS midnight_share,
    ROUND(weekend_avg_kwh / NULLIF(weekday_avg_kwh, 0), 3) AS weekend_surge_ratio
FROM base_metrics
WHERE total_kwh > 0
  AND offpeak_kwh > 0
  AND weekday_avg_kwh > 0
ORDER BY meter_id;