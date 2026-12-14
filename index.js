import { createApp } from './src/app.js';

const port = process.env.PORT !== undefined && process.env.PORT !== '' ? Number(process.env.PORT) : 3000;
const host = process.env.HOST || '0.0.0.0';
const app = createApp();

const server = app.listen(port, host, () => {
  const actual = server.address();
  const shown = actual && typeof actual === 'object' ? actual.port : port;
  console.log(`DevClients AI running at http://localhost:${shown}`);
});

export default app;
