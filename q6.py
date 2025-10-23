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
# return the continents in covid deaths table, where the overall
# amount of new cases is greater than the average number over all the continents, without calculating the
#locations that starts with A in these continents
SELECT continent
FROM covid_db.covid_deaths
GROUP BY continent
HAVING SUM(new_cases)>  (SELECT AVG(new_cases)
                        FROM covid_db.covid_deaths
                        WHERE location NOT LIKE 'A%'  #remove locations starts with A
                        )
""")
print(', '.join(str(row) for row in cursor.fetchall()))