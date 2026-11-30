#Creates a database with a table named population containing 3 fields: city, year, and population.
#The program then simulates population growth for the next 20 years.
#Then, it shows the user population growth for a city visually.
import sqlite3
import numpy as np
import matplotlib.pyplot as plt

def create():
    #database creation
    database_name = 'population_YI.db'
    conn = sqlite3.connect(database_name)
    print('Database created')

    cursor = conn.cursor()

    #creates table for database
    cursor.execute('''CREATE TABLE IF NOT EXISTS population(
                        city TEXT NOT NULL,
                        year INTEGER NOT NULL,
                        population INTEGER NOT NULL)''')

    #commit table creation
    conn.commit()

    #create dataset to insert into table
    cities = [ ("Jacksonville", 2025 , 1017689),
               ("Miami", 2025, 489812),
               ("Tampa", 2025, 413554),
               ("Orlando", 2025, 333888),
               ("Port St. Lucie", 2025, 268062),
               ("St. Petersburg", 2025, 264033),
               ("Cape Coral", 2025, 236264),
               ("Hialeah", 2025, 230968),
               ("Tallahassee", 2025, 204902),
               ("Fort Lauderdale", 2025, 188677)
               ]

    #insert cities dataset into population table
    cursor.executemany("""INSERT INTO population (city, year, population)
                                VALUES(?,?,?)""", cities)

    conn.commit()

    #test inserted data
    print("Inserted record: ", cursor.rowcount)

    #tests code tests for table(don't fully understand it)
    cursor.execute('''SELECT name
                        FROM sqlite_master
                        WHERE type = 'table' AND name = 'population' ''')

    print("Table exists:", cursor.fetchone() is not None)

    conn.close()

create()