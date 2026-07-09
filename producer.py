import sys
import json

import pika
from faker import Faker

from connect import connect_to_db
from models import Contact

credentials = pika.PlainCredentials('guest', 'guest')
connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host='localhost',
        port=5672,
        credentials=credentials,
    )
)

channel = connection.channel()

channel.exchange_declare(
    exchange='email_mock',
    exchange_type='direct',
)
channel.queue_declare(
    queue='email_queue',
    durable=True,
)
channel.queue_bind(
    exchange='email_mock',
    queue='email_queue',
)

fake = Faker()

def create_fake_contact() -> Contact:

    contact = Contact(
        full_name = fake.name(),
        email = fake.email(),
        phone = fake.phone_number(),
    )
    contact.save()

    return contact

def main(count: int):

    connect_to_db()

    for _ in range(count):

        contact = create_fake_contact()

        message = {'contact_id': str(contact.id)}

        channel.basic_publish(
            exchange = 'email_mock',
            routing_key = 'email_queue',
            body = json.dumps(message).encode(),
            properties = pika.BasicProperties(
                delivery_mode = pika.spec.PERSISTENT_DELIVERY_MODE
            )
        )

        print(' [x] Sent %r' % message)
    
    connection.close()


if __name__ == '__main__':

    contacts_count = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    main(contacts_count)