// What each page costs: node measure.mjs https://example.com /page /other
import { createRequire } from 'node:module'

const { chromium } = createRequire(process.cwd() + '/')('@playwright/test')
const [site, ...paths] = process.argv.slice(2)
if (!site) throw new Error('usage: node measure.mjs <site> [paths...]')
const gpu = process.platform === 'darwin' ? ['--use-angle=metal', '--enable-gpu', '--ignore-gpu-blocklist'] : []
const browser = await chromium.launch({ args: gpu })
const kinds = { js: /\.m?js($|\?)/, css: /\.css($|\?)/, font: /\.woff2?($|\?)/, img: /\.(png|jpe?g|webp|avif|svg|gif)($|\?)/ }

for (const path of paths.length ? paths : ['/']) {
  const context = await browser.newContext({ viewport: { width: 1440, height: 900 }, serviceWorkers: 'block' })
  const page = await context.newPage()
  const cdp = await context.newCDPSession(page)
  await cdp.send('Network.enable')
  await cdp.send('Performance.enable')
  const urls = new Map()
  const bytes = new Map()
  cdp.on('Network.responseReceived', (e) => urls.set(e.requestId, e.response.url))
  cdp.on('Network.loadingFinished', (e) => bytes.set(urls.get(e.requestId) ?? e.requestId, e.encodedDataLength))
  await page.goto(new URL(path, site).href, { waitUntil: 'networkidle' })
  const paint = await page.evaluate(() => performance.getEntriesByName('first-contentful-paint')[0]?.startTime ?? 0)
  const busy = async () =>
    (await cdp.send('Performance.getMetrics')).metrics.find((m) => m.name === 'TaskDuration').value
  const before = await busy()
  await page.waitForTimeout(3000)
  const idle = Math.round(((await busy()) - before) / 0.03)
  const sum = (test) => Math.round([...bytes].reduce((n, [u, b]) => n + (test.test(u) ? b : 0), 0) / 1024)
  const by = Object.entries(kinds).map(([k, re]) => `${k} ${sum(re)}K`)
  console.log(`${path}  files ${bytes.size}  ${by.join('  ')}  fcp ${Math.round(paint)}ms  idle ${idle}%`)
  await context.close()
}
await browser.close()
