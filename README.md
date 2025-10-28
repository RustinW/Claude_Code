# Password Generator

A secure, customizable password generator built with Python.

## Features

- **Cryptographically secure**: Uses Python's `secrets` module for secure random generation
- **Customizable length**: Generate passwords of any length (minimum 4 characters)
- **Flexible character sets**: Include/exclude uppercase, lowercase, digits, and special characters
- **Multiple passwords**: Generate multiple passwords at once
- **Ambiguous character exclusion**: Option to exclude easily confused characters (0, O, l, 1, I)
- **Guaranteed diversity**: Ensures at least one character from each selected character type

## Usage

### Basic Usage

Generate a default 16-character password:
```bash
python3 password_generator.py
```

### Options

- `-l, --length`: Set password length (default: 16)
- `-c, --count`: Number of passwords to generate (default: 1)
- `--no-uppercase`: Exclude uppercase letters
- `--no-lowercase`: Exclude lowercase letters
- `--no-digits`: Exclude digits
- `--no-special`: Exclude special characters
- `--exclude-ambiguous`: Exclude ambiguous characters (0, O, l, 1, I)

### Examples

Generate a 20-character password:
```bash
python3 password_generator.py -l 20
```

Generate 5 passwords of 12 characters each:
```bash
python3 password_generator.py -l 12 -c 5
```

Generate a password without special characters:
```bash
python3 password_generator.py --no-special
```

Generate a password excluding ambiguous characters:
```bash
python3 password_generator.py --exclude-ambiguous
```

Generate a numeric-only PIN:
```bash
python3 password_generator.py --no-uppercase --no-lowercase --no-special -l 6
```

## Security

This password generator uses Python's `secrets` module, which is designed for generating cryptographically strong random numbers suitable for managing data such as passwords, account authentication, security tokens, and related secrets.

## Requirements

- Python 3.6 or higher

## License

This is free and unencumbered software released into the public domain.
