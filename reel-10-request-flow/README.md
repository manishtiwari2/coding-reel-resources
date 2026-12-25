# What happens inside your backend: ₹4999 order for ₹1

A tiny shop backend. It shows one common mistake: trusting the price sent by the user.

## Run it
You need [Node.js](https://nodejs.org) 18 or newer. No packages to install.

```
node demo.js
```

It runs the same requests on a broken server and a fixed one.

## The 5 stops of one request
| Stop | What it checks | Bad request gets |
|---|---|---|
| 1. Router | Is this a real address? | 404 |
| 2. Login | Who are you? | 401 |
| 3. Data | Is the item real? Is quantity 1 or more? | 400 |
| 4. Price | How much to charge? | The mistake is here |
| 5. Save | Is this the same Pay tap again? | Same order, not a new one |

## Check your own project
1. Search your backend for code that reads `price`, `amount` or `total` from the request.
2. Take the price from your database instead.
3. Send an `Idempotency-Key` with every Pay request, and save it with the order.
4. On every route, check login and check the data.

This is a learning demo. Orders are kept in memory and the login token is fake.
A real shop also needs a database, real login and a payment provider's own checks.
