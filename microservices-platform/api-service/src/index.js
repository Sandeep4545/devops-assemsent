import express from 'express';
import pg from 'pg';
import amqplib from 'amqplib';

const app = express();
const PORT = process.env.PORT || 8080;
const db = new pg.Pool({ connectionString: process.env.DATABASE_URL });
let ch;

(async () => {
  const conn = await amqplib.connect(process.env.RABBIT_URL);
  ch = await conn.createChannel();
  await ch.assertQueue('jobs');
})();

app.get('/healthz', (_,res) => res.send('ok'));
app.get('/api/enqueue', async (req,res) => {
  const payload = { ts: Date.now() };
  ch.sendToQueue('jobs', Buffer.from(JSON.stringify(payload)));
  await db.query('CREATE TABLE IF NOT EXISTS events(id SERIAL PRIMARY KEY, ts TIMESTAMP, kind TEXT)');
  await db.query('INSERT INTO events(ts, kind) VALUES (now(), $1)', ['enqueue']);
  res.json({queued:true});
});

app.listen(PORT, () => console.log('api up on', PORT));
