# StrategyFi PSX Forecast

[Android download and checksum](https://github.com/HasnainKhelil/strategyfi-psx-forecast/releases/latest) · [User guide](docs/Home.md) · [Discussions](https://github.com/HasnainKhelil/strategyfi-psx-forecast/discussions)

A local desktop and Android app for exploring Pakistan Stock Exchange candle forecasts. The app uses public PSX daily history and can fetch intraday history from the SCS Trade chart feed. CSV import is available as an intraday override.

> **Not financial advice.** Forecasts are uncertain model outputs for research and education. They are not investment recommendations, signals, or guarantees of future prices or returns. Do your own research and consult a qualified professional before making financial decisions.

## Model components

The app uses one forecasting model family with two components:

| Component | Hugging Face repository | Role |
| --- | --- | --- |
| Kronos-small | [NeoQuasar/Kronos-small](https://huggingface.co/NeoQuasar/Kronos-small) | Forecast model |
| Kronos-Tokenizer-base | [NeoQuasar/Kronos-Tokenizer-base](https://huggingface.co/NeoQuasar/Kronos-Tokenizer-base) | Encodes and decodes OHLCV candles |

The PSX app applies the published model to PSX data; the paper did not separately evaluate PSX. Model weights are not included and are downloaded by the model loader on first use. Android builds export ONNX files from the same model and tokenizer; see [android/README.md](android/README.md).

## Desktop setup

Python 3.10 or newer is recommended. On Windows:

```powershell
py -3.11 -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python launch.py
```

The app opens at `http://127.0.0.1:5051`. `run.bat` can start it when the environment is in this folder or in its parent folder. Keep the launcher window open while using the app.

## Features and limits

- PSX company ticker selection, daily history, and experimental weekly/monthly aggregation.
- 5 minute, 15 minute, 30 minute, 1 hour, and 4 hour intraday forecasts using completed candles from SCS Trade.
- Optional local CSV import for intraday candles. The file must include `time, open, high, low, close, volume`; an optional `symbol` column is validated.
- Five decoded samples are averaged by the official predictor. This is an app default and not a claim about every paper experiment.
- Forecast values are model estimates. Invalid OHLC candle geometry is identified instead of silently reshaped.

PSX was not individually evaluated in the Kronos paper, so accuracy for PSX is unverified. Provider delays and missing bars are possible. Reported corporate actions are not independently verified. Future dates skip weekends but do not use the PSX holiday calendar. Source tables do not report turnover; the predictor estimates missing amount from volume and mean OHLC, which is not measured traded value. Read the [model and data notes](docs/model-and-data.md).

## Data and privacy

Daily history comes from PSX public historical data. Intraday history is fetched from SCS Trade for the selected interval. The app binds to `127.0.0.1`, writes its daily cache locally, and processes imported CSVs in memory without uploading them. See [docs/data-and-privacy.md](docs/data-and-privacy.md).

## Android

The Android source for the PSX flavor is included under `android/`. APKs, local SDK files, ONNX exports, signing keys, and release properties are excluded. Follow [android/README.md](android/README.md) for the build prerequisites. Never commit a signing key or `release.properties`.

## Related project

The multi market StrategyFi desktop and Android app is in [strategyfi-main-forecast](https://github.com/HasnainKhelil/strategyfi-main-forecast).

## Contributing, security, license

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Project source is MIT licensed. Upstream Kronos and Lightweight Charts license notices are retained in their respective folders and summarized in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

### Session calendar

Daily and intraday projections skip closures in the [PSX 2026 calendar](https://www.psx.com.pk/psx/exchange/general/calendar-holidays%2B), including 23 March. Lunar dates can change. Other years use weekday patterns and trigger a warning. Weekly and monthly labels represent periods. Special notices override this snapshot. For example, if a shortened session ends at noon, later projected slots are invalid. Check [trading hours](https://www.psx.com.pk/psx/exchange/general/trading-hours) and exchange notices.
