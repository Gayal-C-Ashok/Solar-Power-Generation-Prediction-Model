create database solar_project;
use solar_project;

select * from gpvs_faults;

#Explore Table Structure: Use SQL queries to understand the structure of your tables. You can retrieve information about the columns, data types, and constraints using SQL commands like ‘DESCRIBE’

DESCRIBE gpvs_faults; 

#Summary Statistics: Use SQL to compute summary statistics such as count, mean, median, minimum, maximum, and standard deviation for numerical columns.

#First Moment Business Decision / Measures of Central Tendency

-- Mean for Time column
SELECT AVG(Time) AS mean_Time FROM gpvs_faults;

-- Mean for Ipv column
SELECT AVG(Ipv) AS mean_Ipv FROM gpvs_faults;

-- Mean for Vpv column
SELECT AVG(Vpv) AS mean_Vpv FROM gpvs_faults;

-- Mean for Vdc column
SELECT AVG(Vdc) AS mean_Vdc FROM gpvs_faults;

-- Mean for ia column
SELECT AVG(ia) AS mean_ia FROM gpvs_faults;

-- Mean for ib column
SELECT AVG(ib) AS mean_ib FROM gpvs_faults;

-- Mean for ic column
SELECT AVG(ic) AS mean_ic FROM gpvs_faults;

-- Mean for va column
SELECT AVG(va) AS mean_va FROM gpvs_faults;

-- Mean for vb column
SELECT AVG(vb) AS mean_vb FROM gpvs_faults;

-- Mean for vc column
SELECT AVG(vc) AS mean_vc FROM gpvs_faults;

-- Mean for Iabc column
SELECT AVG(Iabc) AS mean_Iabc FROM gpvs_faults;

-- Mean for If column
SELECT AVG(`if`) AS mean_If FROM gpvs_faults;

-- Mean for Vabc column
SELECT AVG(Vabc) AS mean_Vabc FROM gpvs_faults;

-- Mean for Vf column
SELECT AVG(Vf) AS mean_Vf FROM gpvs_faults;


#median:-

-- Median for Time column
SELECT Time AS median_Time
FROM (
    SELECT Time,
           ROW_NUMBER() OVER (ORDER BY Time) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for Ipv column
SELECT Ipv AS median_Ipv
FROM (
    SELECT Ipv,
           ROW_NUMBER() OVER (ORDER BY Ipv) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for Vpv column
SELECT Vpv AS median_Vpv
FROM (
    SELECT Vpv,
           ROW_NUMBER() OVER (ORDER BY Vpv) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for Vdc column
SELECT Vdc AS median_Vdc
FROM (
    SELECT Vdc,
           ROW_NUMBER() OVER (ORDER BY Vdc) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for ia column
SELECT ia AS median_ia
FROM (
    SELECT ia,
           ROW_NUMBER() OVER (ORDER BY ia) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for ib column
SELECT ib AS median_ib
FROM (
    SELECT ib,
           ROW_NUMBER() OVER (ORDER BY ib) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for ic column
SELECT ic AS median_ic
FROM (
    SELECT ic,
           ROW_NUMBER() OVER (ORDER BY ic) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for va column
SELECT va AS median_va
FROM (
    SELECT va,
           ROW_NUMBER() OVER (ORDER BY va) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for vb column
SELECT vb AS median_vb
FROM (
    SELECT vb,
           ROW_NUMBER() OVER (ORDER BY vb) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for vc column
SELECT vc AS median_vc
FROM (
    SELECT vc,
           ROW_NUMBER() OVER (ORDER BY vc) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for Iabc column
SELECT Iabc AS median_Iabc
FROM (
    SELECT Iabc,
           ROW_NUMBER() OVER (ORDER BY Iabc) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for If column
SELECT `If` AS median_If
FROM (
    SELECT `If`,
           ROW_NUMBER() OVER (ORDER BY `If`) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for Vabc column
SELECT Vabc AS median_Vabc
FROM (
    SELECT Vabc,
           ROW_NUMBER() OVER (ORDER BY Vabc) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

-- Median for Vf column
SELECT Vf AS median_Vf
FROM (
    SELECT Vf,
           ROW_NUMBER() OVER (ORDER BY Vf) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

SELECT `Defective/Non Defective` AS mode_Column3
FROM (
  SELECT `Defective/Non Defective`, COUNT(*) AS frequency
  FROM gpvs_faults
  GROUP BY `Defective/Non Defective`
  ORDER BY frequency DESC
  LIMIT 1
) AS subquery;

SELECT `Defective/Non Defective` AS mode_Column3
FROM (
  SELECT `Defective/Non Defective`, COUNT(*) AS frequency
  FROM gpvs_faults
  GROUP BY `Defective/Non Defective`
  ORDER BY frequency DESC
  LIMIT 1
) AS subquery;


/* Standard Deviation of Time */
SELECT STDDEV(Time) AS Time_stddev
FROM gpvs_faults;

/* Standard Deviation of Ipv */
SELECT STDDEV(Ipv) AS Ipv_stddev
FROM gpvs_faults;

/* Standard Deviation of Vpv */
SELECT STDDEV(Vpv) AS Vpv_stddev
FROM gpvs_faults;

/* Standard Deviation of Vdc */
SELECT STDDEV(Vdc) AS Vdc_stddev
FROM gpvs_faults;

/* Standard Deviation of ia */
SELECT STDDEV(ia) AS ia_stddev
FROM gpvs_faults;

#Standard Deviation 

/* Standard Deviation of ib */
SELECT STDDEV(ib) AS ib_stddev
FROM gpvs_faults;

/* Standard Deviation of ic */
SELECT STDDEV(ic) AS ic_stddev
FROM gpvs_faults;

/* Standard Deviation of va */
SELECT STDDEV(va) AS va_stddev
FROM gpvs_faults;

/* Standard Deviation of vb */
SELECT STDDEV(vb) AS vb_stddev
FROM gpvs_faults;

/* Standard Deviation of vc */
SELECT STDDEV(vc) AS vc_stddev
FROM gpvs_faults;

/* Standard Deviation of Iabc */
SELECT STDDEV(Iabc) AS Iabc_stddev
FROM gpvs_faults;

/* Standard Deviation of If */
SELECT STDDEV(`If`) AS If_stddev
FROM gpvs_faults;

/* Standard Deviation of Vabc */
SELECT STDDEV(Vabc) AS Vabc_stddev
FROM gpvs_faults;

/* Standard Deviation of Vf */
SELECT STDDEV(Vf) AS Vf_stddev
FROM gpvs_faults;

#RANGE

-- Calculate the range of each column in the gpvs_faults table
SELECT MAX(Time) - MIN(Time) AS Time_range
FROM gpvs_faults;

SELECT MAX(Ipv) - MIN(Ipv) AS Ipv_range
FROM gpvs_faults;

SELECT MAX(Vpv) - MIN(Vpv) AS Vpv_range
FROM gpvs_faults;

SELECT MAX(Vdc) - MIN(Vdc) AS Vdc_range
FROM gpvs_faults;

SELECT MAX(ia) - MIN(ia) AS ia_range
FROM gpvs_faults;

SELECT MAX(ib) - MIN(ib) AS ib_range
FROM gpvs_faults;

SELECT MAX(ic) - MIN(ic) AS ic_range
FROM gpvs_faults;

SELECT MAX(va) - MIN(va) AS va_range
FROM gpvs_faults;

SELECT MAX(vb) - MIN(vb) AS vb_range
FROM gpvs_faults;

SELECT MAX(vc) - MIN(vc) AS vc_range
FROM gpvs_faults;

SELECT MAX(Iabc) - MIN(Iabc) AS Iabc_range
FROM gpvs_faults;

SELECT MAX(`If`) - MIN(`If`) AS If_range
FROM gpvs_faults;

SELECT MAX(Vabc) - MIN(Vabc) AS Vabc_range
FROM gpvs_faults;

SELECT MAX(Vf) - MIN(Vf) AS Vf_range
FROM gpvs_faults;

#VARIANCE

-- Calculate the variance of the Time column in the gpvs_faults table
SELECT VARIANCE(Time) AS Time_variance
FROM gpvs_faults;

-- Calculate the variance of the Ipv column in the gpvs_faults table
SELECT VARIANCE(Ipv) AS Ipv_variance
FROM gpvs_faults;

-- Calculate the variance of the Vpv column in the gpvs_faults table
SELECT VARIANCE(Vpv) AS Vpv_variance
FROM gpvs_faults;

-- Calculate the variance of the Vdc column in the gpvs_faults table
SELECT VARIANCE(Vdc) AS Vdc_variance
FROM gpvs_faults;

-- Calculate the variance of the ia column in the gpvs_faults table
SELECT VARIANCE(ia) AS ia_variance
FROM gpvs_faults;

-- Calculate the variance of the ib column in the gpvs_faults table
SELECT VARIANCE(ib) AS ib_variance
FROM gpvs_faults;

-- Calculate the variance of the ic column in the gpvs_faults table
SELECT VARIANCE(ic) AS ic_variance
FROM gpvs_faults;

-- Calculate the variance of the va column in the gpvs_faults table
SELECT VARIANCE(va) AS va_variance
FROM gpvs_faults;

-- Calculate the variance of the vb column in the gpvs_faults table
SELECT VARIANCE(vb) AS vb_variance
FROM gpvs_faults;

-- Calculate the variance of the vc column in the gpvs_faults table
SELECT VARIANCE(vc) AS vc_variance
FROM gpvs_faults;

-- Calculate the variance of the Iabc column in the gpvs_faults table
SELECT VARIANCE(Iabc) AS Iabc_variance
FROM gpvs_faults;

-- Calculate the variance of the If column in the gpvs_faults table
SELECT VARIANCE(`If`) AS If_variance
FROM gpvs_faults;

-- Calculate the variance of the Vabc column in the gpvs_faults table
SELECT VARIANCE(Vabc) AS Vabc_variance
FROM gpvs_faults;

-- Calculate the variance of the Vf column in the gpvs_faults table
SELECT VARIANCE(Vf) AS Vf_variance
FROM gpvs_faults;

#SKEWNESS

-- Calculate skewness for Time column
SELECT ( SUM(POWER(Time - (SELECT AVG(Time) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(Time) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for Ipv column
SELECT ( SUM(POWER(Ipv - (SELECT AVG(Ipv) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(Ipv) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for Vpv column
SELECT ( SUM(POWER(Vpv - (SELECT AVG(Vpv) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(Vpv) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for Vdc column
SELECT ( SUM(POWER(Vdc - (SELECT AVG(Vdc) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(Vdc) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for ia column
SELECT ( SUM(POWER(ia - (SELECT AVG(ia) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(ia) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for ib column
SELECT ( SUM(POWER(ib - (SELECT AVG(ib) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(ib) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for ic column
SELECT ( SUM(POWER(ic - (SELECT AVG(ic) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(ic) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for va column
SELECT ( SUM(POWER(va - (SELECT AVG(va) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(va) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for vb column
SELECT ( SUM(POWER(vb - (SELECT AVG(vb) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(vb) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for vc column
SELECT ( SUM(POWER(vc - (SELECT AVG(vc) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(vc) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for Iabc column
SELECT ( SUM(POWER(Iabc - (SELECT AVG(Iabc) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(Iabc) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for If column
SELECT ( SUM(POWER(`If` - (SELECT AVG(`If`) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(`If`) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for Vabc column
SELECT ( SUM(POWER(Vabc - (SELECT AVG(Vabc) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(Vabc) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;

-- Calculate skewness for Vf column
SELECT ( SUM(POWER(Vf - (SELECT AVG(Vf) FROM gpvs_faults), 3)) / (COUNT(*) * POWER((SELECT STDDEV(Vf) FROM gpvs_faults), 3)) ) AS skewness
FROM gpvs_faults;


#kurtosis

SELECT
  (
    (SUM(POWER(Time - (SELECT AVG(Time) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(Time) FROM gpvs_faults), 4))) - 3
  ) AS Time_kurtosis,

  (
    (SUM(POWER(Ipv - (SELECT AVG(Ipv) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(Ipv) FROM gpvs_faults), 4))) - 3
  ) AS Ipv_kurtosis,

  (
    (SUM(POWER(Vpv - (SELECT AVG(Vpv) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(Vpv) FROM gpvs_faults), 4))) - 3
  ) AS Vpv_kurtosis,

  (
    (SUM(POWER(Vdc - (SELECT AVG(Vdc) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(Vdc) FROM gpvs_faults), 4))) - 3
  ) AS Vdc_kurtosis,

  (
    (SUM(POWER(ia - (SELECT AVG(ia) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(ia) FROM gpvs_faults), 4))) - 3
  ) AS ia_kurtosis,

  (
    (SUM(POWER(ib - (SELECT AVG(ib) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(ib) FROM gpvs_faults), 4))) - 3
  ) AS ib_kurtosis,

  (
    (SUM(POWER(ic - (SELECT AVG(ic) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(ic) FROM gpvs_faults), 4))) - 3
  ) AS ic_kurtosis,

  (
    (SUM(POWER(va - (SELECT AVG(va) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(va) FROM gpvs_faults), 4))) - 3
  ) AS va_kurtosis,

  (
    (SUM(POWER(vb - (SELECT AVG(vb) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(vb) FROM gpvs_faults), 4))) - 3
  ) AS vb_kurtosis,

  (
    (SUM(POWER(vc - (SELECT AVG(vc) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(vc) FROM gpvs_faults), 4))) - 3
  ) AS vc_kurtosis,

  (
    (SUM(POWER(Iabc - (SELECT AVG(Iabc) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(Iabc) FROM gpvs_faults), 4))) - 3
  ) AS Iabc_kurtosis,

  (
    (SUM(POWER(`If` - (SELECT AVG(`If`) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(`If`) FROM gpvs_faults), 4))) - 3
  ) AS If_kurtosis,

  (
    (SUM(POWER(Vabc - (SELECT AVG(Vabc) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(Vabc) FROM gpvs_faults), 4))) - 3
  ) AS Vabc_kurtosis,

  (
    (SUM(POWER(Vf - (SELECT AVG(Vf) FROM gpvs_faults), 4)) /
    (COUNT(*) * POWER((SELECT STDDEV(Vf) FROM gpvs_faults), 4))) - 3
  ) AS Vf_kurtosis
FROM gpvs_faults;
------------------------------------------------------------------------------------------------------------------------
#Typecasting

SELECT 
    CAST(Time AS CHAR(55)) AS Time_str,
    CAST(Ipv AS CHAR(55)) AS Ipv_str,
    CAST(Vpv AS CHAR(55)) AS Vpv_str,
    CAST(Vdc AS CHAR(55)) AS Vdc_str,
    CAST(ia AS CHAR(55)) AS ia_str,
    CAST(ib AS CHAR(55)) AS ib_str,
    CAST(ic AS CHAR(55)) AS ic_str,
    CAST(va AS CHAR(55)) AS va_str,
    CAST(vb AS CHAR(55)) AS vb_str,
    CAST(vc AS CHAR(55)) AS vc_str,
    CAST(Iabc AS CHAR(55)) AS Iabc_str,
    CAST('If' AS CHAR(55)) AS If_str,
    CAST(Vabc AS CHAR(55)) AS Vabc_str,
    CAST(Vf AS CHAR(55)) AS Vf_str
FROM gpvs_faults;

-----------------------------------------------------------------
#Handling Duplicates

# Count duplicates
SELECT 
    Time,
    COUNT(*) AS Time_duplicate_count
FROM gpvs_faults
GROUP BY Time
HAVING COUNT(*) > 1



SELECT 
    Ipv,
    COUNT(*) AS Ipv_duplicate_count
FROM gpvs_faults
GROUP BY Ipv
HAVING COUNT(*) > 1



SELECT 
    Vpv,
    COUNT(*) AS Vpv_duplicate_count
FROM gpvs_faults
GROUP BY Vpv
HAVING COUNT(*) > 1

SELECT 
    Vdc,
    COUNT(*) AS Vdc_duplicate_count
FROM gpvs_faults
GROUP BY Vdc
HAVING COUNT(*) > 1


SELECT 
    ia,
    COUNT(*) AS ia_duplicate_count
FROM gpvs_faults
GROUP BY ia
HAVING COUNT(*) > 1



SELECT 
    ib,
    COUNT(*) AS ib_duplicate_count
FROM gpvs_faults
GROUP BY ib
HAVING COUNT(*) > 1



SELECT 
    ic,
    COUNT(*) AS ic_duplicate_count
FROM gpvs_faults
GROUP BY ic
HAVING COUNT(*) > 1



SELECT 
    va,
    COUNT(*) AS va_duplicate_count
FROM gpvs_faults
GROUP BY va
HAVING COUNT(*) > 1



SELECT 
    vb,
    COUNT(*) AS vb_duplicate_count
FROM gpvs_faults
GROUP BY vb
HAVING COUNT(*) > 1



SELECT 
    vc,
    COUNT(*) AS vc_duplicate_count
FROM gpvs_faults
GROUP BY vc
HAVING COUNT(*) > 1



SELECT 
    Iabc,
    COUNT(*) AS Iabc_duplicate_count
FROM gpvs_faults
GROUP BY Iabc
HAVING COUNT(*) > 1


SELECT 
    'If',
    COUNT(*) AS If_duplicate_count
FROM gpvs_faults
GROUP BY 'If'
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    Vabc,
    COUNT(*) AS Vabc_duplicate_count
FROM gpvs_faults
GROUP BY Vabc
HAVING COUNT(*) > 1



SELECT 
    Vf,
    COUNT(*) AS Vf_duplicate_count
FROM gpvs_faults
GROUP BY Vf
HAVING COUNT(*) > 1;

/*This query will return the ""Column1"" columns and their respective count of duplicates in the ""TABLE_Name"" table.*/

# Drop duplicates
-- Create a temporary table with distinct values from gpvs_faults
CREATE TABLE temp_gpvs_faults AS
SELECT DISTINCT * FROM gpvs_faults;

-- Truncate the original gpvs_faults table
TRUNCATE TABLE gpvs_faults;

-- Insert data from the temporary table into the original gpvs_faults table
INSERT INTO gpvs_faults
SELECT * FROM temp_gpvs_faults;

-- Drop the temporary table
DROP TABLE temp_gpvs_faults;


/*In this Query, a temporary table named ""temp_TABLE_NAME"" is created to hold the unique records using the DISTINCT keyword. Then, the original 
""TABLE_NAME"" table is truncated (emptied), and the unique records are reinserted into it. Finally, the temporary table is dropped.*/


#outlayer treatment

UPDATE gpvs_faults AS e
JOIN (
    SELECT
        Time,
        Ipv,
        Vpv,
        Vdc,
        ia,
        ib,
        ic,
        NTILE(4) OVER (ORDER BY Time) AS Time_quartile
    FROM gpvs_faults
) AS subquery ON e.Time = subquery.Time
SET e.Time = (
    SELECT AVG(Time)
    FROM (
        SELECT
            Time,
            Ipv,
            Vpv,
            Vdc,
            ia,
            ib,
            ic,
            NTILE(4) OVER (ORDER BY Time) AS Time_quartile
        FROM gpvs_faults
    ) AS temp
    WHERE Time_quartile = subquery.Time_quartile
)
WHERE subquery.Time_quartile IN (1, 4);


----------------------------------------------------
UPDATE gpvs_faults AS e
JOIN (
    SELECT
        Time,
        Ipv,
        Vpv,
        Vdc,
        ia,
        ib,
        ic,
        va,
        vb,
        vc,
        Iabc,
        `If`,
        Vabc,
        Vf,
        NTILE(4) OVER (ORDER BY Time) AS Time_quartile
    FROM gpvs_faults
) AS subquery ON e.Time = subquery.Time
SET e.Time = (
    SELECT AVG(Time)
    FROM (
        SELECT
            Time,
            Ipv,
            Vpv,
            Vdc,
            ia,
            ib,
            ic,
            va,
            vb,
            vc,
            Iabc,
            `If`,
            Vabc,
            Vf,
            NTILE(4) OVER (ORDER BY Time) AS Time_quartile
        FROM gpvs_faults
    ) AS temp
    WHERE Time_quartile = subquery.Time_quartile
)
WHERE subquery.Time_quartile IN (1, 4);

select * from gpvs_faults
-----------------------------------------------

#Zero & near Zero Variance features

SELECT
    VARIANCE(Time) AS Time_variance,
    VARIANCE(Ipv) AS Ipv_variance,
    VARIANCE(Vpv) AS Vpv_variance,
    VARIANCE(Vdc) AS Vdc_variance,
    VARIANCE(ia) AS ia_variance,
    VARIANCE(ib) AS ib_variance,
    VARIANCE(ic) AS ic_variance,
    VARIANCE(va) AS va_variance,
    VARIANCE(vb) AS vb_variance,
    VARIANCE(vc) AS vc_variance,
    VARIANCE(Iabc) AS Iabc_variance,
    VARIANCE(`If`) AS If_variance,
    VARIANCE(Vabc) AS Vabc_variance,
    VARIANCE(Vf) AS Vf_variance
FROM gpvs_faults;


#missing values
SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN Time IS NULL THEN 1 ELSE 0 END) AS Time_missing,
    SUM(CASE WHEN Ipv IS NULL THEN 1 ELSE 0 END) AS Ipv_missing,
    SUM(CASE WHEN Vpv IS NULL THEN 1 ELSE 0 END) AS Vpv_missing,
    SUM(CASE WHEN Vdc IS NULL THEN 1 ELSE 0 END) AS Vdc_missing,
    SUM(CASE WHEN ia IS NULL THEN 1 ELSE 0 END) AS ia_missing,
    SUM(CASE WHEN ib IS NULL THEN 1 ELSE 0 END) AS ib_missing,
    SUM(CASE WHEN ic IS NULL THEN 1 ELSE 0 END) AS ic_missing,
    SUM(CASE WHEN va IS NULL THEN 1 ELSE 0 END) AS va_missing,
    SUM(CASE WHEN vb IS NULL THEN 1 ELSE 0 END) AS vb_missing,
    SUM(CASE WHEN vc IS NULL THEN 1 ELSE 0 END) AS vc_missing,
    SUM(CASE WHEN Iabc IS NULL THEN 1 ELSE 0 END) AS Iabc_missing,
    SUM(CASE WHEN `If` IS NULL THEN 1 ELSE 0 END) AS If_missing,
    SUM(CASE WHEN Vabc IS NULL THEN 1 ELSE 0 END) AS Vabc_missing,
    SUM(CASE WHEN Vf IS NULL THEN 1 ELSE 0 END) AS Vf_missing
FROM gpvs_faults;
/*This query provides the count of total rows and the number of missing columns for each column */

# delete null columns

DELETE FROM gpvs_faults
WHERE Time IS NULL
   OR Ipv IS NULL
   OR Vpv IS NULL
   OR Vdc IS NULL
   OR ia IS NULL
   OR ib IS NULL
   OR ic IS NULL
   OR va IS NULL
   OR vb IS NULL
   OR vc IS NULL
   OR Iabc IS NULL
   OR `If` IS NULL
   OR Vabc IS NULL
   OR Vf IS NULL;

#Normalization
--------------------------------------------------------------------------------------------------------
-- Create a temporary table as a copy of gpvs_faults
CREATE TEMPORARY TABLE temp_gpvs_faults AS
SELECT * FROM gpvs_faults;
-- Calculate min and max values for each column
SELECT
    MIN(`Time`) AS min_Time,
    MAX(`Time`) AS max_Time,
    MIN(Ipv) AS min_Ipv,
    MAX(Ipv) AS max_Ipv,
    MIN(Vpv) AS min_Vpv,
    MAX(Vpv) AS max_Vpv,
    MIN(Vdc) AS min_Vdc,
    MAX(Vdc) AS max_Vdc,
    MIN(ia) AS min_ia,
    MAX(ia) AS max_ia,
    MIN(ib) AS min_ib,
    MAX(ib) AS max_ib,
    MIN(ic) AS min_ic,
    MAX(ic) AS max_ic,
    MIN(va) AS min_va,
    MAX(va) AS max_va,
    MIN(vb) AS min_vb,
    MAX(vb) AS max_vb,
    MIN(vc) AS min_vc,
    MAX(vc) AS max_vc,
    MIN(Iabc) AS min_Iabc,
    MAX(Iabc) AS max_Iabc,
    MIN(`If`) AS min_If,
    MAX(`If`) AS max_If,
    MIN(Vabc) AS min_Vabc,
    MAX(Vabc) AS max_Vabc,
    MIN(Vf) AS min_Vf,
    MAX(Vf) AS max_Vf
INTO @min_Time,@max_Time,@min_Ipv, @max_Ipv, @min_Vpv, @max_Vpv, @min_Vdc, @max_Vdc, @min_ia, @max_ia, @min_ib, @max_ib, @min_ic, @max_ic, @min_va, @max_va, @min_vb, @max_vb, @min_vc, @max_vc, @min_Iabc, @max_Iabc, @min_If, @max_If, @min_Vabc, @max_Vabc, @min_Vf, @max_Vf
FROM temp_gpvs_faults;

-- Apply normalization using calculated min and max values
UPDATE temp_gpvs_faults
SET 
	`Time` = IFNULL((Ipv - @min_Time) / NULLIF(@max_Time - @min_Time, 0), 0),
    Ipv = IFNULL((Ipv - @min_Ipv) / NULLIF(@max_Ipv - @min_Ipv, 0), 0),
    Vpv = IFNULL((Vpv - @min_Vpv) / NULLIF(@max_Vpv - @min_Vpv, 0), 0),
    Vdc = IFNULL((Vdc - @min_Vdc) / NULLIF(@max_Vdc - @min_Vdc, 0), 0),
    ia = IFNULL((ia - @min_ia) / NULLIF(@max_ia - @min_ia, 0), 0),
    ib = IFNULL((ib - @min_ib) / NULLIF(@max_ib - @min_ib, 0), 0),
    ic = IFNULL((ic - @min_ic) / NULLIF(@max_ic - @min_ic, 0), 0),
    va = IFNULL((va - @min_va) / NULLIF(@max_va - @min_va, 0), 0),
    vb = IFNULL((vb - @min_vb) / NULLIF(@max_vb - @min_vb, 0), 0),
    vc = IFNULL((vc - @min_vc) / NULLIF(@max_vc - @min_vc, 0), 0),
    Iabc = IFNULL((Iabc - @min_Iabc) / NULLIF(@max_Iabc - @min_Iabc, 0), 0),
    `If` = IFNULL((`If` - @min_If) / NULLIF(@max_If - @min_If, 0), 0),
    Vabc = IFNULL((Vabc - @min_Vabc) / NULLIF(@max_Vabc - @min_Vabc, 0), 0),
    Vf = IFNULL((Vf - @min_Vf) / NULLIF(@max_Vf - @min_Vf, 0), 0);

-- Select the normalized data from the temporary table
SELECT * FROM temp_gpvs_faults;

-------------------------------------------------------------------------------------------------------------

#Discretization/Binning/Grouping

SELECT
    Time,
    NTILE(5) OVER (ORDER BY Time) AS Time_group,
    Ipv,
    NTILE(5) OVER (ORDER BY Ipv) AS Ipv_group,
    Vpv,
    NTILE(5) OVER (ORDER BY Vpv) AS Vpv_group,
    Vdc,
    NTILE(5) OVER (ORDER BY Vdc) AS Vdc_group,
    ia,
    NTILE(5) OVER (ORDER BY ia) AS ia_group,
    ib,
    NTILE(5) OVER (ORDER BY ib) AS ib_group,
    ic,
    NTILE(5) OVER (ORDER BY ic) AS ic_group,
    va,
    NTILE(5) OVER (ORDER BY va) AS va_group,
    vb,
    NTILE(5) OVER (ORDER BY vb) AS vb_group,
    vc,
    NTILE(5) OVER (ORDER BY vc) AS vc_group,
    Iabc,
    NTILE(5) OVER (ORDER BY Iabc) AS Iabc_group,
    `If`,
    NTILE(5) OVER (ORDER BY `If`) AS If_group,
    Vabc,
    NTILE(5) OVER (ORDER BY Vabc) AS Vabc_group,
    Vf,
    NTILE(5) OVER (ORDER BY Vf) AS Vf_group
FROM gpvs_faults

#Dummy Variable Creation

SELECT
    *,
    CASE WHEN `Defective/Non Defective` = 1 THEN 1 ELSE 0 END AS Defective_dummy
FROM gpvs_faults;

#Transformations

DROP TABLE gpvs_faults_transformed
-- Create the new table
CREATE TABLE gpvs_faults_transformed AS
SELECT
    LOG(NULLIF(Ipv, 0)) AS log_transformed_Ipv,
    SQRT(NULLIF(Vpv, 0)) AS sqrt_transformed_Vpv,
    LOG(NULLIF(Vdc, 0)) AS log_transformed_Vdc,
    SQRT(NULLIF(ia, 0)) AS sqrt_transformed_ia,
    ib,
    ic,
    LOG(NULLIF(Iabc, 0)) AS log_transformed_Iabc,
    va,
    vb,
    vc,
    SQRT(NULLIF(`If`, 0)) AS sqrt_transformed_If,
    LOG(NULLIF(Vabc, 0)) AS log_transformed_Vabc,
    SQRT(NULLIF(Vf, 0)) AS sqrt_transformed_Vf
FROM gpvs_faults;


SELECT * FROM gpvs_faults_transformed;