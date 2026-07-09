import json

from models import Authors
from connect import connect_to_db

def load_authors(filepath):

    with open(filepath, 'r', encoding='utf-8') as file:

        data = json.load(file)

        for el in data:

            Authors(
                fullname = el.get('fullname'),
                born_date = el.get('born_date'),
                born_location = el.get('born_location'),
                description = el.get('description')
            ).save()
    
    print('Data successful loaded...')

if __name__ == '__main__':

    connect_to_db()
    load_authors('authors.json')