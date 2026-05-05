#!/usr/bin/env python
"""
Main entry point for the MealMate Buddy Django application.
This script sets up the Django environment and runs the development server.
"""

import os
import sys
import django
from django.core.management import execute_from_command_line

def main():
    """Main function to run the Django application."""
    # Add the current directory to the Python path
    sys.path.insert(0, os.path.dirname(__file__))
    
    # Set the Django settings module
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'meal_mate.settings')
    
    # Setup Django
    django.setup()
    
    # Run the development server
    execute_from_command_line(['manage.py', 'runserver'])

if __name__ == '__main__':
    main()