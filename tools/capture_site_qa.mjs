import { mkdir, writeFile } from 'node:fs/promises';
import { resolve } from 'node:path';

const outputDir = resolve(import.meta.dirname, '..', 'runs', 'growth-v150-qa');
await mkdir(outputDir, { recursive: true });
const target = await fetch('http://127.0.0.1:9222/json/new?' + encodeURIComponent('http://127.0.0.1:4173/'), { method: 'PUT' })
  .then((response) => response.json());
const socket = new WebSocket(target.webSocketDebuggerUrl);
let nextId = 1;
const pending = new Map();
const errors = [];

socket.addEventListener('message', (event) => {
  const message = JSON.parse(event.data);
  if (message.method === 'Runtime.exceptionThrown' || message.method === 'Log.entryAdded') errors.push(message);
  if (!message.id || !pending.has(message.id)) return;
  const { resolve: complete, reject } = pending.get(message.id);
  pending.delete(message.id);
  if (message.error) reject(new Error(JSON.stringify(message.error)));
  else complete(message.result);
});
await new Promise((complete, reject) => {
  socket.addEventListener('open', complete, { once: true });
  socket.addEventListener('error', reject, { once: true });
});

function command(method, params = {}) {
  const id = nextId++;
  return new Promise((complete, reject) => {
    pending.set(id, { resolve: complete, reject });
    socket.send(JSON.stringify({ id, method, params }));
  });
}

async function evaluate(expression) {
  const response = await command('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
  return response.result.value;
}

try {
  await command('Page.enable');
  await command('Runtime.enable');
  await command('Log.enable');
  const results = [];
  for (const width of [1440, 768, 390]) {
    await command('Emulation.setDeviceMetricsOverride', {
      width,
      height: width === 390 ? 844 : 1000,
      deviceScaleFactor: 1,
      mobile: width === 390,
    });
    await command('Page.navigate', { url: 'http://127.0.0.1:4173/' });
    await new Promise((complete) => setTimeout(complete, 900));
    const metrics = await evaluate(`({
      title: document.title,
      h1: document.querySelector('h1')?.innerText || '',
      canonical: document.querySelector('link[rel="canonical"]')?.href || '',
      scrollWidth: document.documentElement.scrollWidth,
      clientWidth: document.documentElement.clientWidth
    })`);
    const screenshot = await command('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
    const name = `landing-${width}.png`;
    await writeFile(resolve(outputDir, name), Buffer.from(screenshot.data, 'base64'));
    results.push({ width, screenshot: name, ...metrics, overflow: metrics.scrollWidth > metrics.clientWidth });
  }
  const paths = [
    '/',
    '/ko/30-second-vocal-check/',
    '/ko/pitch-cent-guide/',
    '/ko/singing-pitch-practice/',
    '/en/30-second-vocal-check/',
    '/pt-br/verificador-vocal-30-segundos/',
    '/hi/30-second-vocal-check/',
    '/sitemap.xml',
    '/robots.txt',
  ];
  const statuses = [];
  for (const path of paths) {
    const response = await fetch(`http://127.0.0.1:4173${path}`);
    statuses.push({ path, status: response.status });
  }
  console.log(JSON.stringify({ ok: errors.length === 0 && results.every((item) => !item.overflow) && statuses.every((item) => item.status === 200), results, statuses, browserErrors: errors.length }, null, 2));
} finally {
  socket.close();
  await fetch(`http://127.0.0.1:9222/json/close/${target.id}`).catch(() => undefined);
}
