import sqlite3
from pathlib import Path


# ==============================
# Database Path
# ==============================

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "iris.db"



# ==============================
# Create Database
# ==============================

def create_database():

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        sepal_length REAL NOT NULL,

        sepal_width REAL NOT NULL,

        petal_length REAL NOT NULL,

        petal_width REAL NOT NULL,

        prediction TEXT NOT NULL,

        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

    )
    """)


    connection.commit()

    connection.close()


    print("Database and table created successfully!")



# ==============================
# Save Prediction
# ==============================

def save_prediction(
    sepal_length,
    sepal_width,
    petal_length,
    petal_width,
    prediction
):

    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()


    cursor.execute(
        """
        INSERT INTO predictions
        (
            sepal_length,
            sepal_width,
            petal_length,
            petal_width,
            prediction
        )

        VALUES (?, ?, ?, ?, ?)

        """,
        (
            sepal_length,
            sepal_width,
            petal_length,
            petal_width,
            prediction
        )
    )


    connection.commit()

    connection.close()


    print("Prediction saved successfully!")



# ==============================
# Latest Prediction
# ==============================

def get_latest_prediction():


    connection = sqlite3.connect(DATABASE_PATH)

    cursor = connection.cursor()


    cursor.execute(
        """
        SELECT *

        FROM predictions

        ORDER BY id DESC

        LIMIT 1

        """
    )


    row = cursor.fetchone()


    connection.close()



    if row:


        return {

            "id": row[0],

            "sepal_length": row[1],

            "sepal_width": row[2],

            "petal_length": row[3],

            "petal_width": row[4],

            "prediction": row[5],

            "created_at": row[6]

        }



    return {

        "message":"No prediction found"

    }