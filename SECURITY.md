# Security policy

## Supported versions

Security fixes are made against the latest source on the default branch. Older downloaded copies may not receive fixes.

## Reporting a vulnerability

Please use [GitHub private vulnerability reporting](https://github.com/HasnainKhelil/strategyfi-psx-forecast/security/advisories/new) when it is available. If it is not available, contact the repository owner privately through GitHub before sharing details publicly. Do not include credentials, account identifiers, or private market data in an issue or pull request.

Include the affected file or feature, a short impact description, and steps to reproduce using synthetic or public data. Allow time for a fix before public disclosure.

## Security notes

- The desktop Flask server binds to `127.0.0.1`; keep it local and do not expose it through a router, reverse proxy, or public tunnel.
- Do not commit `.env` files, broker credentials, API keys, Android signing keys, `release.properties`, downloaded model weights, or private datasets.
- Imported CSV files are untrusted input. Use files from sources you trust.
- The app contacts PSX and SCS Trade. Review their terms and avoid sending private account information.
