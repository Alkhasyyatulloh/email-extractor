# email-extractor

Extract and deduplicate email addresses from your own text files.

## Features
- Case-insensitive deduplication
- Sorted output, optional domain filter
- Reads files or stdin
- No external dependencies

## Usage

```bash
python3 email_extractor.py notes.txt --domain example.com
python3 email_extractor.py --help
```

## Tests

```bash
python3 -m unittest test_email_extractor -v
```

## License

MIT
