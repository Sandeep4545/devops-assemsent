import os, json, pika, psycopg2

conn = psycopg2.connect(os.environ['DATABASE_URL'])
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS events(id SERIAL PRIMARY KEY, ts TIMESTAMP, kind TEXT)")
conn.commit()

params = pika.URLParameters(os.environ['RABBIT_URL'])
channel = pika.BlockingConnection(params).channel()
channel.queue_declare(queue='jobs')

def handle(ch, method, properties, body):
    data = json.loads(body)
    cur.execute("INSERT INTO events(ts, kind) VALUES (now(), %s)", ('processed',))
    conn.commit()
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel.basic_qos(prefetch_count=10)
channel.basic_consume(queue='jobs', on_message_callback=handle)
print('worker running')
channel.start_consuming()
