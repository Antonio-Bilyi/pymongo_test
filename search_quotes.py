from models import Quotes, Authors
from connect import connect_to_db

def parse_command(user_input: str):

    key, _, value = user_input.partition(':')
    key = key.strip().lower()
    value = value.strip()

    if not key and not value:

        return None
    
    return key, value

def search_by_tag(tag: str):

    return Quotes.objects(tags = tag.strip().lower())

def search_by_author(name: str):

    author = Authors.objects(fullname = name).first()

    return Quotes.objects(author = author)

def search_by_tags(tags: str):

    tags = [tag.strip() for tag in tags.split(',') if tag.strip()]

    return Quotes.objects(tags__in = tags)

def print_quotes(quotes):

    quotes = list(quotes)

    if not quotes:

        print('Quotes have not found!')

        return
    
    for quote in quotes:

        author = quote.author.fullname
        tags = ', '.join(quote.tags)

        print(f'{quote.quote} - {author} [{tags}]')

def handle_command(key: str, value: str):

    if key == 'name':

        print_quotes(search_by_author(value))
    
    elif key == 'tag':

        print_quotes(search_by_tag(value))
    
    elif key == 'tags':

        print_quotes(search_by_tags(value))
    
    else:
        print('Invalid command!')

def main():

    connect_to_db()

    print('Enter a command: ')

    while True:
        
        input_command = input('> ').strip()

        if input_command == 'exit':

            print('Have a nice day!')
            
            break

        parsed_command = parse_command(input_command)

        key, value = parsed_command

        handle_command(key, value)

if __name__ == '__main__':

    main()

