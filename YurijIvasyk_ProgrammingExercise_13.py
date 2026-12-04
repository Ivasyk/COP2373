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

    #if cursor.fetchone() is not None:
    #    print("Table exists:", cursor.fetchone() is not None)
    #    cursor.execute('''DELETE FROM population''')
    #    conn.commit()
    #else:
    #    print("Creating table")

    #creates table for database
    cursor.execute('''CREATE TABLE IF NOT EXISTS population(
                        city TEXT NOT NULL,
                        year INTEGER NOT NULL,
                        population INTEGER NOT NULL)''')

    #dataleak bug fix(clears table of previous values before running initialization)
    cursor.execute('''DELETE FROM population''')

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

    #check amount of inserted rows
    #print("Inserted record: ", cursor.rowcount)

    #selects everything to test if data was inserted properly
    #cursor.execute("SELECT * FROM population")
    #rows = cursor.fetchall()
    #for row in rows:
    #    print(row)

    cursor.close()
    conn.close()

#set arguments on function creation to save headache, modularity is not a priority at the moment
def popgrowth(database_name="population_YI.db", time = 20, start = 2025):
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()

    cursor.execute('''SELECT city, population
                    FROM population
                    WHERE year = ?''', (start,))

    baseline = cursor.fetchall()

    #set an rng seed for more consistent random numbers
    rng = np.random.default_rng(42)
    projected_growth = []

    #creates new population for every new year based off controlled random numbers
    #with a range of 3% loss to 5% gain, specifically generates and applies a multiplier
    #to avoid negatives and be more inline with realistic linear/exponential growth
    for city, pop in baseline:
        current_pop = float(pop)
        growth = rng.uniform( 0.97, 1.05, size=time)
        for step, rate in enumerate(growth, start=1):
            year = start + step
            current_pop = round(current_pop * rate)
            projected_growth.append((city, year, int(current_pop)))

    cursor.executemany('''INSERT INTO population (city, year, population)
                        VALUES (?, ?, ?)''', projected_growth)

    conn.commit()
    conn.close()

    #tests to see if amount of new rows were properly added
    #print(f"Inserted {len(projected_growth)} new growth rows ({start + 1}-{start + time})")

def plot_city(database_name="population_YI.db"):
    conn = sqlite3.connect(database_name)
    cursor = conn.cursor()

    #makes sure to only select one of each city since the table now has multiple cities
    #corresponding to population growth
    cursor.execute('''SELECT DISTINCT city FROM population ORDER BY city ASC''')
    city_list = [row[0] for row in cursor.fetchall()]

    #prints all the cities in order with clear numbers next to them to make user input easy
    for city in city_list:
        print(f"{city_list.index(city) + 1}).{city}")


    #loop asks user to put input for which city they want
    while True:
        choice = input("\nWhich city would you like to see the population growth of?: ")
        #checking for int type rather than immediately typecasting makes it impossible to throw an error
        if choice.isdigit():
            #typecasting later rather than at input saves a lot of headache
            num = int(choice)
            #checks to make sure user picked an option from the list
            if 1 <= num <= len(city_list):
                citychoice = city_list[num - 1]
                break
        print('Please enter a number 1-10')

    cursor.execute('''SELECT year, population
                        FROM population 
                        WHERE city = ?''', (citychoice,))

    GoT = cursor.fetchall()
    conn.close()

    years = [row[0] for row in GoT]
    populationcount = [row[1] for row in GoT]

    plt.figure(figsize = (10,10))
    plt.plot(years, populationcount)
    #extra formatting to make the graph readable
    plt.title(f"{citychoice} Population ({years[0]}-{years[-1]})")
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.show()

create()
popgrowth()
plot_city()