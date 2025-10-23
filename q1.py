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
#return the (sum of new_cases february MINUS sum of new_cases march)
SELECT T1.sum - T2.sum #here we calculate
FROM ( SELECT SUM(new_cases) as sum #this is the sum of new_cases in february
       FROM covid_db.covid_deaths
       WHERE MONTH(date) =2) as T1,
       ( SELECT SUM(new_cases) as sum #this is the sum of new_cases in february
       FROM covid_db.covid_deaths
       WHERE MONTH(date) =3) as T2
""")

print(', '.join(str(row) for row in cursor.fetchall()))