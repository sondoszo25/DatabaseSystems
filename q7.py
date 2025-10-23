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
# for each location return the average of new cases for all the months ,
# the max and min monthly amount of new cases

SELECT location,AVG(t1.sum),MAX(t1.sum),MIN(t1.sum)
FROM (SELECT location ,SUM(new_cases) as sum
FROM covid_db.covid_deaths
GROUP BY location,MONTH(date)) as t1  # do sum(new_cases) for all the months in every location
GROUP BY location

""")
print(', '.join(str(row) for row in cursor.fetchall()))