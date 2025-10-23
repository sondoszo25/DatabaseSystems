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
# return the days where there were more new vaccinations
#than 20000000 in the continent Asia
SELECT T.date,T.totalnewvac as daily_vaccinations
FROM 
(SELECT date,SUM(new_vaccinations) as totalnewvac
FROM covid_db.covid_vaccination
WHERE continent = "Asia"
GROUP BY date) as T
WHERE T.totalnewvac >=20000000
 
 
""")
print(', '.join(str(row) for row in cursor.fetchall()))
