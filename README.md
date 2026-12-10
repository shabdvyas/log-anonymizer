# Log Anonymizer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-CLI-lightgrey)

Redacts emails, IP addresses, card numbers, API keys and tokens from log files before sharing them.

## Features

- Redacts email addresses, IPv4 addresses and card-like numbers
- Redacts API keys, tokens and passwords in key=value form
- Reads from a file or stdin, writes to a file or stdout
- Reports how many items were redacted

## How to Run

```bash
python3 log_anonymizer.py --help
```

```bash
python3 log_anonymizer.py app.log --output clean.log
cat app.log | python3 log_anonymizer.py
```

## Example Output

```
User [EMAIL] logged in from [IP] with token [TOKEN]
[redacted 3 item(s)]
```

## Author

**Shabd Vyas** — Junior AI Engineer
