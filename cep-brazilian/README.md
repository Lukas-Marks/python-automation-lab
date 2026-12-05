# Day 002 — Brazilian Postal Code Lookup

A command-line tool that retrieves public address data from the ViaCEP API. It validates postal codes, uses a request timeout, and returns selected address fields as JSON.

## Requirements

Python 3.10+; no third-party dependencies. Internet access is required for live lookups.

## Usage

```bash
python cep_lookup.py 01001-000
```

## Tests

```bash
python -m unittest discover -s tests -v
```

Tests mock HTTP responses with synthetic data and do not contact the API.

## Limitations

Single postal code per execution; no caching or retry mechanism. Live API availability and response format may change. Avoid bulk requests. See https://viacep.com.br/ for service documentation.
