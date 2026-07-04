SELECT
    COUNT(*) AS TotalJobs,
    COUNT(Profile) AS ProfileAvailable,
    SUM(CASE WHEN Profile IS NULL THEN 1 ELSE 0 END) AS NullProfiles
FROM JobOpenings;