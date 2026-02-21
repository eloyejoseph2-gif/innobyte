#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'kingsukh_guesthouse.settings')
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Check that it's installed and "
            "available on the path of your Python executable, and that it has "
            "been installed correctly (and make sure the first line of the "
            "above exception is the word 'ImportError')."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
