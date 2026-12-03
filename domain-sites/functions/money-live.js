// Live money numbers for the money widget (tools/money-live): GET /api/money-live and /api/money-live?btc.
// Served on any host that loads the widget (Faithwell /money/, Paywell). Brad 2026-12-03: show the U.S. debt
// ticking up live, Bitcoin ticking live with a graph, and the dollar's value, side by side.
// Sources stay in code only (never shown on our sites):
//   U.S. debt: Treasury "Debt to the Penny" https://fiscaldata.treasury.gov/datasets/debt-to-the-penny/
//   Bitcoin price + daily history: https://api.exchange.coinbase.com (fallback https://api.kraken.com)
//   Dollar buying power: CPI-U (BLS series CUUR0000SA0) https://www.bls.gov/cpi/ , annual averages below,
//   latest month fetched live.

const TREASURY = 'https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v2/accounting/od/debt_to_penny';
const UA = { 'user-agent': 'money-live/1 (+public numbers widget)', accept: 'application/json' };

// CPI-U annual averages (1982-84 = 100).
const CPI = [[1913, 9.9], [1915, 10.1], [1920, 20.0], [1925, 17.5], [1930, 16.7], [1935, 13.7], [1940, 14.0],
  [1945, 18.0], [1950, 24.1], [1955, 26.8], [1960, 29.6], [1965, 31.5], [1970, 38.8], [1971, 40.5], [1975, 53.8],
  [1980, 82.4], [1985, 107.6], [1990, 130.7], [1995, 152.4], [2000, 172.2], [2005, 195.3], [2010, 218.1],
  [2015, 237.0], [2020, 258.8], [2021, 271.0], [2022, 292.7], [2023, 304.7], [2024, 313.7]];

const json = (data, maxAge) => new Response(JSON.stringify(data), {
  headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': `public, max-age=${maxAge}`,
    'access-control-allow-origin': '*' },
});

// Small edge cache so every visitor shares one upstream call.
async function cached(key, ttl, make) {
  const cache = caches.default;
  const req = new Request('https://money-live.cache/' + key);
  const hit = await cache.match(req);
  if (hit) return hit.json();
  const data = await make();
  if (data) await cache.put(req, new Response(JSON.stringify(data), { headers: { 'cache-control': `public, max-age=${ttl}` } }));
  return data;
}

async function getJson(u) {
  const r = await fetch(u, { headers: UA });
  if (!r.ok) throw new Error(u + ' ' + r.status);
  return r.json();
}

async function debt() {
  return cached('debt-v1', 6 * 3600, async () => {
    const q = '?fields=record_date,tot_pub_debt_out_amt&filter=record_date:gte:1993-01-01&sort=record_date&page[size]=10000';
    const { data } = await getJson(TREASURY + q);
    const rows = data.map((d) => [d.record_date, Number(d.tot_pub_debt_out_amt)]).filter((r) => r[1] > 0);
    if (!rows.length) return null;
    const last = rows[rows.length - 1];
    const lastT = Date.parse(last[0] + 'T00:00:00Z');
    // Growth per second, from the past year.
    let base = rows[0];
    for (const r of rows) { if (Date.parse(r[0] + 'T00:00:00Z') <= lastT - 365 * 864e5) base = r; }
    const perSec = (last[1] - base[1]) / ((lastT - Date.parse(base[0] + 'T00:00:00Z')) / 1000);
    // One point a month for the chart.
    const series = []; let month = '';
    for (const r of rows) { if (r[0].slice(0, 7) !== month) { month = r[0].slice(0, 7); series.push([r[0], r[1]]); } }
    series.push(last);
    return { amount: last[1], date: last[0], perSec, series };
  });
}

async function btcPrice() {
  return cached('btc-price-v1', 5, async () => {
    try {
      const t = await getJson('https://api.exchange.coinbase.com/products/BTC-USD/ticker');
      return { price: Number(t.price), at: Date.now() };
    } catch {
      const k = await getJson('https://api.kraken.com/0/public/Ticker?pair=XBTUSD');
      const v = Object.values(k.result)[0];
      return { price: Number(v.c[0]), at: Date.now() };
    }
  });
}

async function btcHistory() {
  return cached('btc-hist-v1', 3600, async () => {
    try {
      const c = await getJson('https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400');
      return c.map((x) => [new Date(x[0] * 1000).toISOString().slice(0, 10), x[4]]).reverse(); // ~300 days, oldest first
    } catch {
      const k = await getJson('https://api.kraken.com/0/public/OHLC?pair=XBTUSD&interval=1440');
      const v = Object.entries(k.result).find(([n]) => n !== 'last')[1];
      return v.map((x) => [new Date(x[0] * 1000).toISOString().slice(0, 10), Number(x[4])]);
    }
  });
}

async function cpiNow() {
  return cached('cpi-v1', 86400, async () => {
    try {
      const r = await getJson('https://api.bls.gov/publicAPI/v2/timeseries/data/CUUR0000SA0');
      const d = r.Results.series[0].data[0];
      return { value: Number(d.value), label: `${d.periodName} ${d.year}` };
    } catch { return null; }
  });
}

const safe = (p) => p.catch(() => null);

export async function moneyLive(request, url) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return new Response(null, { status: 405 });
  if (url.searchParams.has('btc')) return json({ btc: await safe(btcPrice()) }, 5);
  const [d, p, h, c] = await Promise.all([safe(debt()), safe(btcPrice()), safe(btcHistory()), safe(cpiNow())]);
  const cpi = CPI.slice();
  if (c && c.value) cpi.push([new Date().getUTCFullYear(), c.value]);
  return json({ debt: d, btc: p, btcHistory: h, cpi, cpiLabel: c ? c.label : '2024' }, 60);
}
