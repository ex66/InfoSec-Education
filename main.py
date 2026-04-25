from database import init_db
from gui import InfoSecApp

def main():
    db_connection = init_db()
    app = InfoSecApp(db_connection)
    app.mainloop()
    db_connection.close()
    
if __name__ == "__main__":
    main()