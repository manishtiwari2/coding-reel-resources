// A tiny shop backend. Every request passes 5 stops. No packages needed.
const http = require('node:http');

const products = { 'dsa-course': { price: 4999 } };
const tokens = new Map([['demo-token', 'student-1']]); // demo login only

function createServer({ fixed }) {
  const orders = [];
  const byKey = new Map();

  return http.createServer(async (req, res) => {
    const send = (status, data) => {
      res.writeHead(status, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify(data));
    };

    // Stop 1: router
    if (req.method !== 'POST' || req.url !== '/orders') return send(404, { error: 'no such route' });

    // Stop 2: login check
    const user = tokens.get((req.headers.authorization || '').replace('Bearer ', ''));
    if (!user) return send(401, { error: 'please log in' });

    // Stop 3: data check
    let text = '';
    for await (const chunk of req) {
      text += chunk;
      if (text.length > 10_000) return send(413, { error: 'too big' });
    }
    let body;
    try { body = JSON.parse(text); } catch { return send(400, { error: 'bad JSON' }); }
    const { item, qty, price } = body || {};
    if (!Object.hasOwn(products, item) || !Number.isInteger(qty) || qty < 1) {
      return send(400, { error: 'bad item or qty' });
    }

    // Stop 4: price. The mistake: trusting what the user sent.
    const amount = fixed ? products[item].price * qty : price * qty;

    // Stop 5: save. Same key from the same user = same order.
    const key = fixed && req.headers['idempotency-key'] && `${user}:${req.headers['idempotency-key']}`;
    if (key && byKey.has(key)) return send(200, byKey.get(key));
    const order = { orderId: orders.length + 1, user, item, qty, charged: amount };
    orders.push(order);
    if (key) byKey.set(key, order);
    send(201, order);
  });
}

module.exports = { createServer };
