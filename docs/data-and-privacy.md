# Data and privacy

Daily candles are requested from PSX public historical endpoints. Intraday candles are requested from the SCS Trade chart feed when a forecast is generated. Those providers may receive request metadata such as the selected symbol and timeframe; their availability, rate limits, and terms can change.

The desktop server binds to `127.0.0.1`. Daily market data may be cached in a local `data_cache/` folder. An imported CSV is read in memory and is not uploaded by the app. Do not include private account data or credentials in a CSV.

The Android app runs model inference on the device and needs internet access for live market data. It does not require a remote inference server. The app does not place trades.
