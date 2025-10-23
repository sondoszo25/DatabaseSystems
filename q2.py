import mysql.connector
if __name__ == '__main__':
 mydb = mysql.connector.connect(
host="localhost",
user="root",
password="root",
database="covid_db",
port='3307',
)
cursor = mydb.cursor()
cursor.execute("""

#take only the first 1000 rows in the data base and for each date find where both locations
#have the same amount of new cases and the amount is > 1000
SELECT
T1.date as date, T1.new_cases, T1.location as loc1, T2.location as loc2
FROM
(SELECT *
 FROM covid_db.covid_deaths
 LIMIT 1000 #take only the first 1000 rows
 ) as T1,
(SELECT *
 FROM covid_db.covid_deaths
 LIMIT 1000 #take only the first 1000 rows
 ) as T2

WHERE
T1.date = T2.date
AND
T1.location < T2.location #to prevent duplicates
AND
T1.new_cases = T2.new_cases
AND
T1.new_cases > 1000
""")


print(', '.join(str(row) for row in cursor.fetchall()))
