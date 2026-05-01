@echo off
:: ship-day.bat — convenience launcher for tracker/ship-day.py
:: Run this from the repo root.
::
:: Usage examples:
::   ship-day 3 vespers-sleep-tracker --homepage https://vespers.lovable.app
::   ship-day 3 --manual --homepage https://replit.com/@wretcher207/vespers
::   ship-day 3 vespers-sleep-tracker --homepage ... --dry-run
::
:: Just wraps: python tracker/ship-day.py %*

python tracker\ship-day.py %*
