const express = require('express');
const path = require('path');
const { Pool } = require('pg');
const cors = require('cors');
const { count } = require('console');

const app = express();
const port = process.env.PORT || 5000;

app.use(cors());

const pool = new Pool({
  user: 'postgres',
  host: '127.0.0.1',
  database: 'finanalys',
  password: 'Fehu12345',
  port: 5432,
});

app.get('/api/test', (req, res) => {
  res.json({ message: 'Will add soon!' });
});

app.get('/api/invest_system_count', async (req, res) => {
  res.json({ count: 2500000 });
});

app.get('/api/invest_users_count', async (req, res) => {
  res.json({ count: 0 });
});

app.get('/api/users_coin_count', async (req, res) => {
  res.json({ count: 0 });
});

app.get('/api/users_count', async (req, res) => {
  res.json({ count: 0 });
});

app.get('/api/coins_moving', async (req, res) => {
  res.json({ count: 0 });
});

app.get('/api/invest_transaction_count', async (req, res) => {
  res.json({ count: 0 });
});

app.get('/api/market_cap_eur', async (req, res) => {
  try {
    const result = await pool.query('SELECT eur FROM fehu_rates ORDER BY recorded_at DESC LIMIT 1');
    
    if (result.rows.length > 0) {
      const marketCapEur = result.rows[0].eur * 2500000 * 0.15;
      res.json({ count: marketCapEur });
    } else {
      res.status(404).json({ error: 'Data not found' });
    }
  } catch (err) {
    console.error('Error fetching market cap in EUR:', err);
    res.status(500).json({ error: 'Internal server error' });
  }
});

app.get('/api/rates', async (req, res) => {
  try {
    const result = await pool.query('SELECT usd, eur, gbp, try_rate, krw, zar, sar, rub, mxn, jpy, idr, inr, cny, cad, brl, aud, ars, gold, byn, chf, nzd, pln, sgd, ils, thb, aed, jod, kwd, hkd, kyd FROM fehu_rates ORDER BY recorded_at DESC LIMIT 1');
    res.json(result.rows[0]);
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Internal server error' });
  }
});

app.get('/api/get_last_coin_count', async (req, res) => {
  try {
    const result = await pool.query('SELECT count FROM count_coins ORDER BY recorded_at DESC LIMIT 1;');
    res.json({ count: result.rows[0].count });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Internal server error' });
  }
});

app.get('/api/get_market_cap', async (req, res) => {
  try {
    const coinResult = await pool.query('SELECT count FROM count_coins ORDER BY recorded_at DESC LIMIT 1');
    const rateResult = await pool.query('SELECT eur FROM fehu_rates ORDER BY recorded_at DESC LIMIT 1');

    if (coinResult.rows.length > 0 && rateResult.rows.length > 0) {
      const marketCap = coinResult.rows[0].count * rateResult.rows[0].eur;
      res.json({ count: marketCap });
    } else {
      res.status(404).json({ error: 'Data not found' });
    }
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Internal server error' });
  }
});

app.get('/api/get_monthly_coin_addition', async (req, res) => {
  try {
    const result = await pool.query('SELECT count FROM count_coins ORDER BY recorded_at DESC LIMIT 1;');
    res.json({ count: result.rows[0].count });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Internal server error' });
  }
});

app.get('/api/get_total_operations', async (req, res) => {
  try {
    const result = await pool.query('SELECT count FROM user_transactions ORDER BY recorded_at DESC LIMIT 1');
    res.json({ count: result.rows[0].count });
  } catch (err) {
    console.error(err);
    res.status(500).json({ error: 'Internal server error' });
  }
});

app.get('/api/get_currency_data', async (req, res) => {
  const { currency, range } = req.query;

  // let dateCondition;
  // switch (range) {
  //   case '1M':
  //     dateCondition = "current_date - interval '1 month'";
  //     break;
  //   case '3M':
  //     dateCondition = "current_date - interval '3 month'";
  //     break;
  //   case '6M':
  //     dateCondition = "current_date - interval '6 month'";
  //     break;
  //   case '1W':
  //     dateCondition = "current_date - interval '1 week'";
  //     break;
  //   default:
  //     dateCondition = "current_date - interval '1 month'";
  // }
  // const chartDataQuery = `
  //   SELECT date_trunc('day', recorded_at) as date, ${currency.toLowerCase()} as rate 
  //   FROM fehu_rates 
  //   WHERE ${currency.toLowerCase()} IS NOT NULL 
  //   AND recorded_at >= ${dateCondition}
  //   ORDER BY recorded_at DESC
  // `;
  const chartDataQuery = `
    SELECT date_trunc('day', recorded_at) as date, ${currency.toLowerCase()} as rate 
    FROM fehu_rates 
    WHERE ${currency.toLowerCase()} IS NOT NULL 
    ORDER BY recorded_at DESC 
    LIMIT 400
  `;

  const historyQuery = `
    SELECT id, recorded_at, ${currency.toLowerCase()} as rate 
    FROM fehu_rates 
    WHERE ${currency.toLowerCase()} IS NOT NULL 
    ORDER BY recorded_at DESC 
    LIMIT 24
  `;

  try {
    const chartDataResult = await pool.query(chartDataQuery);
    const historyResult = await pool.query(historyQuery);

    res.json({
      chartLabels: chartDataResult.rows.map(row => row.date.toLocaleDateString()),
      chartValues: chartDataResult.rows.map(row => row.rate),
      history: historyResult.rows
    });
  } catch (err) {
    console.error('Error fetching currency data:', err);
    res.status(500).json({ error: 'Internal server error' });
  }
});


app.use(express.static(path.join(__dirname, 'build')));

app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'build', 'index.html'));
});

app.listen(port, () => {
  console.log(`Server is running on port ${port}`);
});

