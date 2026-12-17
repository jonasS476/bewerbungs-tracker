import sqlite3

verbindung = sqlite3.connect("Bewerbungen.db")
zeiger = verbindung.cursor
zeiger.execute("SELECT * FROM Bewerbungen")

verbindung.commit()
verbindung.close()
