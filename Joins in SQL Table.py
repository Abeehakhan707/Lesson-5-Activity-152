import sqlite3
import pandas as pd

database = "database.sqlite"
conn = sqlite3.connect(database)

print("Connected to database successfully")


inner_join = pd.read_sql("""
SELECT 
    p.Player_Name,
    t.Team_Name
FROM Player p
INNER JOIN Team t
ON p.Country_Name = t.Team_Name
""", conn)

print("\nINNER JOIN")
print(inner_join)


outer_join = pd.read_sql("""
SELECT 
    t.Team_Name,
    p.Player_Name
FROM Team t
LEFT OUTER JOIN Player p
ON t.Team_Name = p.Country_Name
""", conn)

print("\nOUTER JOIN")
print(outer_join)


cross_join = pd.read_sql("""
SELECT 
    t.Team_Name,
    m.Match_Id
FROM Team t
CROSS JOIN Match m
""", conn)

print("\nCROSS JOIN")
print(cross_join)


union_clause = pd.read_sql("""
SELECT Team_Name AS Names
FROM Team

UNION

SELECT Player_Name AS Names
FROM Player
""", conn)

print("\nUNION CLAUSE")
print(union_clause)


conn.close()
print("\nDatabase connection closed")