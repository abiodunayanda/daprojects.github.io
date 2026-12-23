-- Import the CSVs into sites and annual_monitoring first; keep blank numeric cells NULL.
-- Verify the grain and join integrity before calculating KPIs.
SELECT SiteID, Year, COUNT(*) AS record_count
FROM annual_monitoring
GROUP BY SiteID, Year
HAVING COUNT(*) > 1;

SELECT SiteID, COUNT(*) AS record_count FROM sites GROUP BY SiteID HAVING COUNT(*) > 1;

SELECT a.SiteID FROM annual_monitoring a LEFT JOIN sites s ON a.SiteID = s.SiteID WHERE s.SiteID IS NULL;

SELECT a.Year, s.Region,
       SUM(CASE WHEN a.SpillCount IS NOT NULL AND a.SpillHours IS NOT NULL THEN a.SpillCount END) AS paired_spills,
       SUM(CASE WHEN a.SpillCount IS NOT NULL AND a.SpillHours IS NOT NULL THEN a.SpillHours END) AS paired_hours,
       SUM(CASE WHEN a.SpillCount IS NULL OR a.SpillHours IS NULL THEN 1 ELSE 0 END) AS incomplete_records,
       SUM(CASE WHEN a.MonitoringCoveragePct < 90 THEN 1 ELSE 0 END) AS coverage_review_flags
FROM annual_monitoring a
JOIN sites s ON a.SiteID = s.SiteID
GROUP BY a.Year, s.Region
ORDER BY a.Year, s.Region;
