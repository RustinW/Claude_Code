#!/usr/bin/env python3
"""
Secure Password Generator
Generates strong, random passwords with customizable options.
"""

import argparse
import secrets
import string
import sys


def generate_password(
    length=16,
    use_uppercase=True,
    use_lowercase=True,
    use_digits=True,
    use_special=True,
    exclude_ambiguous=False
):
    """
    Generate a secure random password.

    Args:
        length (int): Length of the password (minimum 4)
        use_uppercase (bool): Include uppercase letters
        use_lowercase (bool): Include lowercase letters
        use_digits (bool): Include digits
        use_special (bool): Include special characters
        exclude_ambiguous (bool): Exclude ambiguous characters (0, O, l, 1, I)

    Returns:
        str: Generated password
    """
    if length < 4:
        raise ValueError("Password length must be at least 4 characters")

    # Build character sets
    char_sets = []
    all_chars = ""

    if use_uppercase:
        uppercase = string.ascii_uppercase
        if exclude_ambiguous:
            uppercase = uppercase.replace('O', '').replace('I', '')
        char_sets.append(uppercase)
        all_chars += uppercase

    if use_lowercase:
        lowercase = string.ascii_lowercase
        if exclude_ambiguous:
            lowercase = lowercase.replace('l', '')
        char_sets.append(lowercase)
        all_chars += lowercase

    if use_digits:
        digits = string.digits
        if exclude_ambiguous:
            digits = digits.replace('0', '').replace('1', '')
        char_sets.append(digits)
        all_chars += digits

    if use_special:
        special = "!@#$%^&*()_+-=[]{}|;:,.<>?"
        char_sets.append(special)
        all_chars += special

    if not all_chars:
        raise ValueError("At least one character type must be selected")

    # Ensure at least one character from each selected set
    password = []
    for char_set in char_sets:
        password.append(secrets.choice(char_set))

    # Fill the rest of the password with random characters
    for _ in range(length - len(password)):
        password.append(secrets.choice(all_chars))

    # Shuffle to avoid predictable patterns
    secrets.SystemRandom().shuffle(password)

    return ''.join(password)


def generate_multiple_passwords(count, **kwargs):
    """Generate multiple passwords."""
    passwords = []
    for _ in range(count):
        passwords.append(generate_password(**kwargs))
    return passwords


def main():
    parser = argparse.ArgumentParser(
        description="Generate secure random passwords",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s                          # Generate one 16-character password
  %(prog)s -l 20                    # Generate 20-character password
  %(prog)s -l 12 -c 5               # Generate 5 passwords of 12 characters each
  %(prog)s --no-special             # Generate password without special characters
  %(prog)s -l 16 --exclude-ambiguous # Exclude ambiguous characters (0, O, l, 1, I)
        """
    )

    parser.add_argument(
        '-l', '--length',
        type=int,
        default=16,
        help='Length of the password (default: 16)'
    )

    parser.add_argument(
        '-c', '--count',
        type=int,
        default=1,
        help='Number of passwords to generate (default: 1)'
    )

    parser.add_argument(
        '--no-uppercase',
        action='store_true',
        help='Exclude uppercase letters'
    )

    parser.add_argument(
        '--no-lowercase',
        action='store_true',
        help='Exclude lowercase letters'
    )

    parser.add_argument(
        '--no-digits',
        action='store_true',
        help='Exclude digits'
    )

    parser.add_argument(
        '--no-special',
        action='store_true',
        help='Exclude special characters'
    )

    parser.add_argument(
        '--exclude-ambiguous',
        action='store_true',
        help='Exclude ambiguous characters (0, O, l, 1, I)'
    )

    args = parser.parse_args()

    try:
        passwords = generate_multiple_passwords(
            args.count,
            length=args.length,
            use_uppercase=not args.no_uppercase,
            use_lowercase=not args.no_lowercase,
            use_digits=not args.no_digits,
            use_special=not args.no_special,
            exclude_ambiguous=args.exclude_ambiguous
        )

        for password in passwords:
            print(password)

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
