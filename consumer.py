import json
import time

import pika
from mongoengine.errors import DoesNotExist

from connect import connect_to_db
from models import Contact

credentials = pika.PlainCredentials('guest', 'guest')

connection = pika.BlockingConnection(
    pika.ConnectionParameters(
        host = 'localhost',
        port = 5672,
        credentials = credentials
    )
)

channel = connection.channel()

connect_to_db()

channel.queue_declare(
    queue='email_queue',
    durable=True
)
print(' [*] Waiting for message... To exit press CTRL + C')

def send_email(contact: Contact):

    print(f' [x] Sending email to {contact.email} ({contact.full_name})... ')
    time.sleep(1)
    print(f' [x] Email to {contact.email} has sended!')

def callback(ch, method, properties, body):

    message = json.loads(body.decode())
    print(f' [x] Received {message}')

    contact_id = message['contact_id']

    try:

        contact = Contact.objects.get(id = contact_id)
    
    except DoesNotExist:
        
        print(f' [x] Contact {contact_id} not found...')
        ch.basic_ack(delivery_tag = method.delivery_tag)

        return
    
    send_email(contact)
    contact.update(set__is_sent=True)

    print(f' [x] Done: {method.delivery_tag}')
    ch.basic_ack(delivery_tag = method.delivery_tag)

channel.basic_qos(prefetch_count=1)
channel.basic_consume(queue='email_queue', on_message_callback=callback)


if __name__ == '__main__':

    channel.start_consuming()