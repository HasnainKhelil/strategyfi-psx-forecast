# Model and data notes

## Model components

The app loads `NeoQuasar/Kronos-small` and its `NeoQuasar/Kronos-Tokenizer-base` tokenizer. Kronos is an autoregressive model trained for financial candle sequences. The tokenizer converts OHLCV inputs to model tokens and decodes forecast tokens back into candle values.

PSX was not one of the paper's individually evaluated exchanges. This repository applies the published model to PSX data. It does not reproduce the paper's backtest or establish profitability or accuracy for PSX.

## Input and output

Daily forecasts use completed PSX OHLCV history. Weekly and monthly candles are aggregated from completed daily candles and are experimental. Intraday forecasts request the selected interval from SCS Trade and exclude unfinished candles when identifiable. An optional CSV can replace the downloaded intraday history for a forecast; it is processed locally.

## Known limitations

- Source data can be late, incomplete, corrected, or unavailable.
- Future timestamps are approximate and do not include the official PSX holiday calendar or special sessions.
- Corporate action adjustment is not independently verified.
- PSX historical tables omit traded value. The predictor estimates missing amount from volume and mean OHLC; this is not measured turnover.
- A forecast is a sampled model estimate, not future market data, a probability of profit, or a trading recommendation.
