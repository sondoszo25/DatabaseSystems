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
# return the amount of new cases, in location that have 
# the highest population, and the average of new cases is greater than 3
SELECT SUM(new_cases)
FROM covid_db.covid_deaths
GROUP BY location
having AVG(new_cases)>3 AND MAX(population)>= (SELECT MAX(population)
                                                FROM covid_db.covid_deaths)
""")
print(', '.join(str(row) for row in cursor.fetchall()))
