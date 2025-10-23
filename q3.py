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
# return the average amount of new tests, on days where the
#positive_rate is higher than average
SELECT AVG(new_tests) as avg
FROM covid_db.covid_vaccination
WHERE positive_rate >( SELECT AVG(positive_rate) as prAvg
                           FROM covid_db.covid_vaccination
                           WHERE positive_rate <> '')
AND new_tests <> ''
""")
print(', '.join(str(row) for row in cursor.fetchall()))
