from mongoengine import connect

import os
from dotenv import load_dotenv

load_dotenv()

mongo_user = os.getenv('MONGO_USER')
mongodb_pass = os.getenv('MONGO_PASS')
domain = os.getenv('MONGO_DOMAIN')
db_name = os.getenv('MONGO_DBNAME')

def connect_to_db():

    connect(
        host=f"""mongodb+srv://{mongo_user}:{mongodb_pass}@{domain}/{db_name}?retryWrites=true&w=majority""",
        tls=True
    )

if __name__ == '__main__':

    connect_to_db()