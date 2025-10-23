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
#returns the continents which average new cases is greater than
#the average of new cases of locations where the average population is lower
#than the global average population
SELECT continent
FROM covid_db.covid_deaths
GROUP BY continent
#check for each continent if average new cases is greater than
#the average of new cases of the locations we took from the subquery
HAVING AVG(new_cases) > (   #calculate AVG(new_cases) for each location where the average population
                            #is lower than the global average population
    SELECT AVG(t.avg) 
    FROM (
        SELECT location, AVG(new_cases) AS avg 
        FROM covid_db.covid_deaths
        GROUP BY location    
        #check if the avg(population) for each location if its smaller than the global average population
        HAVING AVG(population) < (SELECT AVG(population) FROM covid_db.covid_deaths) 
    ) AS t
)
                      
      """)
print(', '.join(str(row) for row in cursor.fetchall()))