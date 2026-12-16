# Inventory Management & Automated Reporting System

A Python coursework project that consolidates electronics inventory data, generates operational reports, and supports product selection through a command-line interface.

## Business problem
Inventory information is distributed across manufacturer, price, and service-date files. Combining these records by item ID enables reporting on inventory condition, maintenance status, and product availability.

## Features
- Integrate three comma-delimited text datasets containing seven sample items using dictionaries.
- Generate six reports for the supplied dataset: full inventory, three product categories, overdue service dates, and damaged items.
- Sort reports by manufacturer, item ID, service date, or price as appropriate.
- Search by manufacturer and product type; exclude damaged and overdue items.
- Select the highest-priced eligible matching item and suggest the closest-priced eligible alternative from another manufacturer, when available.

## Technology
Python 3; standard library (`datetime`, `sys`, `collections`); file I/O, dictionaries, sets, sorting, and object-oriented programming. No third-party dependencies.

## Repository structure
- `part1.py`: procedural data integration and reporting.
- `part2.py`: class-based reporting and interactive search.
- `ManufacturerList.txt`, `PriceList.txt`, `ServiceDatesList.txt`: original sample inputs.
- `examples/`: example reports regenerated from the original inputs.

## Getting started
Run these commands from the repository root:

```bash
python3 part1.py
python3 part2.py
```

Enter a phrase such as `Apple laptop` at the prompt, or `q` to exit. Both scripts write reports to the working directory. Generated root-level reports are ignored by Git.

## Data and demonstration notes
The original sample service dates range from 2020 to 2023. As of December 2026 all seven records are overdue, so the interactive search returns `No such item in inventory` for the original dataset. To demonstrate successful recommendations, use a temporary copy of the inputs and replace service dates with future dates. For example, with all service dates set to `12/31/2099`, `Apple laptop` returns the Apple laptop ($999) and suggests the Dell laptop ($799). The damaged Lenovo laptop remains ineligible.

## Limitations and future improvements
- Input parsing assumes simple comma-separated fields and valid numeric prices; malformed rows are not comprehensively validated.
- Missing or invalid service dates are treated as eligible by the second script's date parser.
- Service dates are compared with the current date and time, so items dated today may be considered overdue.
- Search uses substring matching rather than natural-language processing.
- The original scripts are preserved; potential improvements include explicit schema validation, configurable report paths, and automated regression tests.

## Verification
Both original scripts were executed successfully during repository packaging. A temporary future-date fixture was also used to verify a successful product recommendation and damaged-item exclusion. Example reports were regenerated using `part1.py`; the original uploaded overdue report was not chronologically sorted.
