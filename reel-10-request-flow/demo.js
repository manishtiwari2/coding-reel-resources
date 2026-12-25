// Run: node demo.js
const { createServer } = require('./server');

const login = { authorization: 'Bearer demo-token' };
const cheat = { item: 'dsa-course', qty: 1, price: 1 };

async function send(port, path, headers, body) {
  const res = await fetch(`http://127.0.0.1:${port}${path}`, { method: 'POST', headers, body: JSON.stringify(body) });
  return `${res.status} ${await res.text()}`;
}

async function run(fixed) {
  const server = createServer({ fixed }).listen(0);
  const port = server.address().port;
  const pay = { ...login, 'idempotency-key': 'cart-77' };
  console.log(`\n--- ${fixed ? 'FIXED' : 'BROKEN'} server ---`);
  console.log('wrong address :', await send(port, '/order', login, cheat));
  console.log('no login      :', await send(port, '/orders', {}, cheat));
  console.log('qty -1        :', await send(port, '/orders', login, { ...cheat, qty: -1 }));
  console.log('price 1       :', await send(port, '/orders', pay, cheat));
  console.log('tap Pay again :', await send(port, '/orders', pay, cheat));
  server.close();
}

run(false).then(() => run(true));
