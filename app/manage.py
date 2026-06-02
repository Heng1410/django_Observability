#!/usr/bin/env python
# This tells the system this file should run with Python.

"""Django's command-line utility for administrative tasks."""
# This is Django's default description for manage.py.

import os
# This imports os so we can set environment variables.

import sys
# This imports sys so Django can read command-line arguments.


def main():
    # This defines the main function that starts Django.

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    # This tells Django which settings file to use.

    import otel_setup
    # This loads our OpenTelemetry setup before Django starts handling requests.

    try:
        # This starts a block that may fail if Django is not installed.

        from django.core.management import execute_from_command_line
        # This imports Django's command runner.

    except ImportError as exc:
        # This catches the error if Django cannot be imported.

        raise ImportError(
            # This raises a clearer error message.

            "Couldn't import Django. Are you sure it's installed and "
            # This is the first part of the error message.

            "available on your PYTHONPATH environment variable? Did you "
            # This is the second part of the error message.

            "forget to activate a virtual environment?"
            # This is the final part of the error message.

        ) from exc
        # This keeps the original error attached.

    execute_from_command_line(sys.argv)
    # This runs the Django command, such as runserver.


if __name__ == "__main__":
    # This checks if this file is being run directly.

    main()
    # This starts Django.