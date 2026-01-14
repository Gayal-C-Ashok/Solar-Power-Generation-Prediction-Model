create database solar_project;
use solar_project;
# First Moment Business Decision / Measures of Central Tendency


# mean of Time
SELECT AVG(Time) AS mean_column1
FROM gpvs_faults;

# mean of Ipv
SELECT AVG(Ipv) AS mean_column2
FROM gpvs_faults;

# mean of Vpv
SELECT AVG(Vpv) AS mean_column3
FROM gpvs_faults;

# mean of Vdc
SELECT AVG(Vdc) AS mean_column4
FROM gpvs_faults;

# mean of ia
SELECT AVG(ia) AS mean_column5
FROM gpvs_faults;

# mean of ib
SELECT AVG(ib) AS mean_column6
FROM gpvs_faults;

# mean of ic
SELECT AVG(ic) AS mean_column7
FROM gpvs_faults;

# mean of va
SELECT AVG(va) AS mean_column8
FROM gpvs_faults;

# mean of vb
SELECT AVG(vb) AS mean_column9
FROM gpvs_faults;

# mean of vc
SELECT AVG(vc) AS mean_column10
FROM gpvs_faults;

# mean of Iabc
SELECT AVG(Iabc) AS mean_column11
FROM gpvs_faults;

# mean of if
SELECT AVG(`If`) AS mean_column12
FROM gpvs_faults;

# mean of Vabc
SELECT AVG(Vabc) AS mean_column13
FROM gpvs_faults;

# mean of Vf
SELECT AVG(Vf) AS mean_column14
FROM gpvs_faults;



# median of Time
SELECT Time AS median_Column1
FROM (
SELECT Time, ROW_NUMBER() OVER (ORDER BY Time) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;


# median of Ipv
SELECT Ipv AS median_Column2
FROM (
SELECT Ipv, ROW_NUMBER() OVER (ORDER BY Ipv) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of Vpv
SELECT Vpv AS median_Column3
FROM (
SELECT Vpv, ROW_NUMBER() OVER (ORDER BY Vpv) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of Vdc
SELECT Vdc AS median_Column4
FROM (
SELECT Vdc, ROW_NUMBER() OVER (ORDER BY Vdc) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of ia
SELECT ia AS median_Column5
FROM (
SELECT ia, ROW_NUMBER() OVER (ORDER BY ia) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of ib
SELECT ib AS median_Column6
FROM (
SELECT ib, ROW_NUMBER() OVER (ORDER BY ib) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of ic
SELECT ic AS median_Column7
FROM (
SELECT ic, ROW_NUMBER() OVER (ORDER BY ic) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of va
SELECT va AS median_Column8
FROM (
SELECT va, ROW_NUMBER() OVER (ORDER BY va) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of vb
SELECT vb AS median_Column9
FROM (
SELECT vb, ROW_NUMBER() OVER (ORDER BY vb) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of vc
SELECT vc AS median_Column10
FROM (
SELECT vc, ROW_NUMBER() OVER (ORDER BY vc) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;


# median of Iabc
SELECT Iabc AS median_Column11
FROM (
SELECT Iabc, ROW_NUMBER() OVER (ORDER BY Iabc) AS row_num,
COUNT(*) OVER () AS total_count
FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;

# median of if
SELECT `If` AS median_Column
FROM (
    SELECT `If`, ROW_NUMBER() OVER (ORDER BY `If`) AS row_num,
    COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;




# median of Vabc
SELECT Vabc AS median_Column13
FROM (
    SELECT Vabc, 
        ROW_NUMBER() OVER (ORDER BY Vabc) AS row_num,
        COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;


# median of Vf
SELECT Vf AS median_Column14
FROM (
    SELECT Vf, 
           ROW_NUMBER() OVER (ORDER BY Vf) AS row_num,
           COUNT(*) OVER () AS total_count
    FROM gpvs_faults
) AS subquery
WHERE row_num = (total_count + 1) / 2 OR row_num = (total_count + 2) / 2;


#mode of Time
SELECT Time AS mode_Column
FROM (
    SELECT Time, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY Time
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- Ipv
SELECT Ipv AS mode_Column
FROM (
    SELECT Ipv, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY Ipv
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- Vpv
SELECT Vpv AS mode_Column
FROM (
    SELECT Vpv, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY Vpv
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- Vdc
SELECT Vdc AS mode_Column
FROM (
    SELECT Vdc, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY Vdc
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- ia
SELECT ia AS mode_Column
FROM (
    SELECT ia, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY ia
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- ib
SELECT ib AS mode_Column
FROM (
    SELECT ib, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY ib
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- ic
SELECT ic AS mode_Column
FROM (
    SELECT ic, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY ic
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- va
SELECT va AS mode_Column
FROM (
    SELECT va, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY va
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- vb
SELECT vb AS mode_Column
FROM (
    SELECT vb, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY vb
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- vc
SELECT vc AS mode_Column
FROM (
    SELECT vc, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY vc
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- Iabc
SELECT Iabc AS mode_Column
FROM (
    SELECT Iabc, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY Iabc
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- If
SELECT 'If' AS mode_Column
FROM (
    SELECT 'If', COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY 'If'
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- Vabc
SELECT Vabc AS mode_Column
FROM (
    SELECT Vabc, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY Vabc
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;

-- Vf
SELECT Vf AS mode_Column
FROM (
    SELECT Vf, COUNT(*) AS frequency
    FROM gpvs_faults
    GROUP BY Vf
    ORDER BY frequency DESC
    LIMIT 1
) AS subquery;


#Second Moment Business Decision / Measures of Dispersion

# Standard Deviation of 

SELECT STDDEV(Time) AS Column_stddev1
FROM gpvs_faults;

SELECT STDDEV(Ipv) AS Column_stddev2
FROM gpvs_faults;

SELECT STDDEV(Vpv) AS Column_stddev3
FROM gpvs_faults;

SELECT STDDEV(Vdc) AS Column_stddev4
FROM gpvs_faults;

SELECT STDDEV(ia) AS Column_stddev5
FROM gpvs_faults;

SELECT STDDEV(ib) AS Column_stddev6
FROM gpvs_faults;

SELECT STDDEV(ic) AS Column_stddev7
FROM gpvs_faults;

SELECT STDDEV(va) AS Column_stddev8
FROM gpvs_faults;

SELECT STDDEV(vb) AS Column_stddev9
FROM gpvs_faults;

SELECT STDDEV(vc) AS Column_stddev10
FROM gpvs_faults;

SELECT STDDEV(Iabc) AS Column_stddev11
FROM gpvs_faults;

SELECT STDDEV(`If`) AS Column_stddev12 
FROM gpvs_faults;


SELECT STDDEV(Vabc) AS Column_stddev13
FROM gpvs_faults;

SELECT STDDEV(Vf) AS Column_stddev14
FROM gpvs_faults;




# Range of Years of Column5:
SELECT MAX(Time) - MIN(Time) AS Column_range1
FROM gpvs_faults;

SELECT MAX(Ipv) - MIN(Ipv) AS Column_range2
FROM gpvs_faults;

SELECT MAX(Vpv) - MIN(Vpv) AS Column_range3
FROM gpvs_faults;

SELECT MAX(Vdc) - MIN(Vdc) AS Column_range4
FROM gpvs_faults;

SELECT MAX(ia) - MIN(ia) AS Column_range5
FROM gpvs_faults;

SELECT MAX(ib) - MIN(ib) AS Column_range6
FROM gpvs_faults;

SELECT MAX(ic) - MIN(ic) AS Column_range7
FROM gpvs_faults;

SELECT MAX(va) - MIN(va) AS Column_range8
FROM gpvs_faults;

SELECT MAX(vb) - MIN(vb) AS Column_range9
FROM gpvs_faults;

SELECT MAX(vc) - MIN(vc) AS Column_range10
FROM gpvs_faults;

SELECT MAX(Iabc) - MIN(Iabc) AS Column_range11
FROM gpvs_faults;

SELECT MAX('If') - MIN('If') AS Column_range12
FROM gpvs_faults;

SELECT MAX(Vabc) - MIN(Vabc) AS Column_range13
FROM gpvs_faults;

SELECT MAX(Vf) - MIN(Vf) AS Column_range14
FROM gpvs_faults;








# Variance of Performance Column6
SELECT VARIANCE(Time) AS performance_variance1
FROM gpvs_faults;

SELECT VARIANCE(Ipv) AS performance_variance2
FROM gpvs_faults;

SELECT VARIANCE(Vpv) AS performance_variance3
FROM gpvs_faults;

SELECT VARIANCE(Vdc) AS performance_variance4
FROM gpvs_faults;

SELECT VARIANCE(ia) AS performance_variance5
FROM gpvs_faults;

SELECT VARIANCE(ib) AS performance_variance6
FROM gpvs_faults;

SELECT VARIANCE(ic) AS performance_variance7
FROM gpvs_faults;

SELECT VARIANCE(va) AS performance_variance8
FROM gpvs_faults;

SELECT VARIANCE(vb) AS performance_variance9
FROM gpvs_faults;

SELECT VARIANCE(vc) AS performance_variance10
FROM gpvs_faults;

SELECT VARIANCE(Iabc) AS performance_variance11
FROM gpvs_faults;

SELECT VARIANCE('If') AS performance_variance12
FROM gpvs_faults;

SELECT VARIANCE(Vabc) AS performance_variance13
FROM gpvs_faults;

SELECT VARIANCE(Vf) AS performance_variance14
FROM gpvs_faults;


#Third Moment Business Decision / Skewness

SELECT
(
SUM(POWER(Time - (SELECT AVG(Time) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Time) FROM gpvs_faults), 3))
) AS skewness_Time,

(
SUM(POWER(Ipv - (SELECT AVG(Ipv) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Ipv) FROM gpvs_faults), 3))
) AS skewness_Ipv,

(
SUM(POWER(Vpv - (SELECT AVG(Vpv) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vpv) FROM gpvs_faults), 3))
) AS skewness_Vpv,

(
SUM(POWER(Vdc - (SELECT AVG(Vdc) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vdc) FROM gpvs_faults), 3))
) AS skewness_Vdc,

(
SUM(POWER(ia - (SELECT AVG(ia) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(ia) FROM gpvs_faults), 3))
) AS skewness_ia,

(
SUM(POWER(ib - (SELECT AVG(ib) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(ib) FROM gpvs_faults), 3))
) AS skewness_ib,

(
SUM(POWER(ic - (SELECT AVG(ic) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(ic) FROM gpvs_faults), 3))
) AS skewness_ic,

(
SUM(POWER(va - (SELECT AVG(va) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(va) FROM gpvs_faults), 3))
) AS skewness_va,

(
SUM(POWER(vb - (SELECT AVG(vb) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(vb) FROM gpvs_faults), 3))
) AS skewness_vb,

(
SUM(POWER(vc - (SELECT AVG(vc) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(vc) FROM gpvs_faults), 3))
) AS skewness_vc,

(
SUM(POWER(Iabc - (SELECT AVG(Iabc) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Iabc) FROM gpvs_faults), 3))
) AS skewness_Iabc,

(
SUM(POWER('If' - (SELECT AVG('If') FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV('If') FROM gpvs_faults), 3))
) AS skewness_If,

(
SUM(POWER(Vabc - (SELECT AVG(Vabc) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vabc) FROM gpvs_faults), 3))
) AS skewness_Vabc,

(
SUM(POWER(Vf - (SELECT AVG(Vf) FROM gpvs_faults), 3)) /
(COUNT(*) * POWER((SELECT STDDEV(Vf) FROM gpvs_faults), 3))
) AS skewness_Vf

FROM gpvs_faults;


#Fourth Moment Business Decision / Kurtosis

SELECT
(
(SUM(POWER(Time - (SELECT AVG(Time) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Time) FROM gpvs_faults), 4))) - 3
) AS kurtosis_Time,

(
(SUM(POWER(Ipv - (SELECT AVG(Ipv) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Ipv) FROM gpvs_faults), 4))) - 3
) AS kurtosis_Ipv,

(
(SUM(POWER(Vpv - (SELECT AVG(Vpv) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vpv) FROM gpvs_faults), 4))) - 3
) AS kurtosis_Vpv,

(
(SUM(POWER(Vdc - (SELECT AVG(Vdc) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vdc) FROM gpvs_faults), 4))) - 3
) AS kurtosis_Vdc,

(
(SUM(POWER(ia - (SELECT AVG(ia) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(ia) FROM gpvs_faults), 4))) - 3
) AS kurtosis_ia,

(
(SUM(POWER(ib - (SELECT AVG(ib) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(ib) FROM gpvs_faults), 4))) - 3
) AS kurtosis_ib,

(
(SUM(POWER(ic - (SELECT AVG(ic) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(ic) FROM gpvs_faults), 4))) - 3
) AS kurtosis_ic,

(
(SUM(POWER(va - (SELECT AVG(va) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(va) FROM gpvs_faults), 4))) - 3
) AS kurtosis_va,

(
(SUM(POWER(vb - (SELECT AVG(vb) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(vb) FROM gpvs_faults), 4))) - 3
) AS kurtosis_vb,

(
(SUM(POWER(vc - (SELECT AVG(vc) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(vc) FROM gpvs_faults), 4))) - 3
) AS kurtosis_vc,

(
(SUM(POWER(Iabc - (SELECT AVG(Iabc) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Iabc) FROM gpvs_faults), 4))) - 3
) AS kurtosis_Iabc,

(
(SUM(POWER('If' - (SELECT AVG('If') FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV('If') FROM gpvs_faults), 4))) - 3
) AS kurtosis_If,

(
(SUM(POWER(Vabc - (SELECT AVG(Vabc) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vabc) FROM gpvs_faults), 4))) - 3
) AS kurtosis_Vabc,

(
(SUM(POWER(Vf - (SELECT AVG(Vf) FROM gpvs_faults), 4)) /
(COUNT(*) * POWER((SELECT STDDEV(Vf) FROM gpvs_faults), 4))) - 3
) AS kurtosis_Vf

FROM gpvs_faults;

#Graphical Representation
#SQL is focused on querying and manipulating data at the database level rather than generating visual representations of the data. SQL is used to extract the 
#necessary data from the database, and then the retrieved data is typically processed and visualized using other programming languages or tools.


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


#Handling Duplicates

# Count duplicates
SELECT 
    Time,
    COUNT(*) AS Time_duplicate_count
FROM gpvs_faults
GROUP BY Time
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    Ipv,
    COUNT(*) AS Ipv_duplicate_count
FROM gpvs_faults
GROUP BY Ipv
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    Vpv,
    COUNT(*) AS Vpv_duplicate_count
FROM gpvs_faults
GROUP BY Vpv
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    Vdc,
    COUNT(*) AS Vdc_duplicate_count
FROM gpvs_faults
GROUP BY Vdc
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    ia,
    COUNT(*) AS ia_duplicate_count
FROM gpvs_faults
GROUP BY ia
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    ib,
    COUNT(*) AS ib_duplicate_count
FROM gpvs_faults
GROUP BY ib
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    ic,
    COUNT(*) AS ic_duplicate_count
FROM gpvs_faults
GROUP BY ic
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    va,
    COUNT(*) AS va_duplicate_count
FROM gpvs_faults
GROUP BY va
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    vb,
    COUNT(*) AS vb_duplicate_count
FROM gpvs_faults
GROUP BY vb
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    vc,
    COUNT(*) AS vc_duplicate_count
FROM gpvs_faults
GROUP BY vc
HAVING COUNT(*) > 1

UNION ALL

SELECT 
    Iabc,
    COUNT(*) AS Iabc_duplicate_count
FROM gpvs_faults
GROUP BY Iabc
HAVING COUNT(*) > 1

UNION ALL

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

UNION ALL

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

CREATE TABLE gpvs_faults_scaled AS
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
    'If',
    Vabc,
    Vf,
    (Ipv - MIN(Ipv) OVER ()) / (MAX(Ipv) OVER () - MIN(Ipv) OVER ()) AS scaled_Ipv,
    (Vpv - MIN(Vpv) OVER ()) / (MAX(Vpv) OVER () - MIN(Vpv) OVER ()) AS scaled_Vpv,
    (Vdc - MIN(Vdc) OVER ()) / (MAX(Vdc) OVER () - MIN(Vdc) OVER ()) AS scaled_Vdc,
    (ia - MIN(ia) OVER ()) / (MAX(ia) OVER () - MIN(ia) OVER ()) AS scaled_ia,
    (ib - MIN(ib) OVER ()) / (MAX(ib) OVER () - MIN(ib) OVER ()) AS scaled_ib,
    (ic - MIN(ic) OVER ()) / (MAX(ic) OVER () - MIN(ic) OVER ()) AS scaled_ic,
    (va - MIN(va) OVER ()) / (MAX(va) OVER () - MIN(va) OVER ()) AS scaled_va,
    (vb - MIN(vb) OVER ()) / (MAX(vb) OVER () - MIN(vb) OVER ()) AS scaled_vb,
    (vc - MIN(vc) OVER ()) / (MAX(vc) OVER () - MIN(vc) OVER ()) AS scaled_vc,
    (Iabc - MIN(Iabc) OVER ()) / (MAX(Iabc) OVER () - MIN(Iabc) OVER ()) AS scaled_Iabc,
    ('If' - MIN('If') OVER ()) / (MAX('If') OVER () - MIN('If') OVER ()) AS scaled_If,
    (Vabc - MIN(Vabc) OVER ()) / (MAX(Vabc) OVER () - MIN(Vabc) OVER ()) AS scaled_Vabc,
    (Vf - MIN(Vf) OVER ()) / (MAX(Vf) OVER () - MIN(Vf) OVER ()) AS scaled_Vf
FROM gpvs_faults;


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
FROM gpvs_faults;

#Dummy Variable Creation

SELECT
    Time,
    CASE WHEN Time = 'value1' THEN 1 ELSE 0 END AS Time_dummy_value1,
    CASE WHEN Time = 'value2' THEN 1 ELSE 0 END AS Time_dummy_value2,
    CASE WHEN Time = 'value3' THEN 1 ELSE 0 END AS Time_dummy_value3,
    -- Repeat for other categorical values in the Time column
    
    Ipv,
    CASE WHEN Ipv = 'value1' THEN 1 ELSE 0 END AS Ipv_dummy_value1,
    CASE WHEN Ipv = 'value2' THEN 1 ELSE 0 END AS Ipv_dummy_value2,
    CASE WHEN Ipv = 'value3' THEN 1 ELSE 0 END AS Ipv_dummy_value3,
    -- Repeat for other categorical values in the Ipv column
    
    -- Repeat the above structure for other categorical columns
    
    Vf,
    CASE WHEN Vf = 'value1' THEN 1 ELSE 0 END AS Vf_dummy_value1,
    CASE WHEN Vf = 'value2' THEN 1 ELSE 0 END AS Vf_dummy_value2,
    CASE WHEN Vf = 'value3' THEN 1 ELSE 0 END AS Vf_dummy_value3
    -- Repeat for other categorical values in the Vf column
FROM gpvs_faults;

#Transformations


-- Create the new table
CREATE TABLE gpvs_faults_transformed AS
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
    LOG(Vf) AS transformed_Vf,
    SQRT(Vf) AS transformed_Vf_sqrt
FROM gpvs_faults;
