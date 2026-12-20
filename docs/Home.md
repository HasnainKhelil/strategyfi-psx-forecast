# StrategyFi user guide

**Not financial advice.** Results vary between runs and can be wrong.

## Android installation

Get PSX-Only.apk and its checksum from [Releases](https://github.com/HasnainKhelil/strategyfi-psx-forecast/releases/latest). On Windows run `Get-FileHash PSX-Only.apk` and compare the full SHA-256 digest before opening the APK on an arm64 Android 7+ phone. The original signed build predates the new disclaimer in the source.

Keep the app open during inference. After 30 seconds in the background the engine shuts down and unfinished work may be lost. Internet access is needed for prices.

## First forecast

Select a company and Daily. The app averages five sampled paths over 12 steps after 40 completed sessions. Check the last session date before reading the orange candles. If a candle is missing, check the raw table for inconsistent prices.

Intraday history comes from SCS Trade. For 5m, 15m, 30m, 1h and 4h the history and forecast lengths are 480/96, 160/32, 120/24, 80/12 and 90/18 respectively. For CSV import use time, open, high, low, close and volume with opening timestamps in Pakistan time or an explicit offset. PSX accuracy is unverified.

## Troubleshooting

If the ticker list fails, check provider availability and retry later. Allow time for both Hugging Face downloads on the first desktop run. If history is insufficient, choose another interval or symbol.

[Desktop setup](https://github.com/HasnainKhelil/strategyfi-psx-forecast#desktop-setup) · [Build Android](https://github.com/HasnainKhelil/strategyfi-psx-forecast/blob/main/android/README.md) · [Privacy](https://github.com/HasnainKhelil/strategyfi-psx-forecast/blob/main/docs/data-and-privacy.md) · [Report vulnerabilities privately](https://github.com/HasnainKhelil/strategyfi-psx-forecast/security/advisories/new)
