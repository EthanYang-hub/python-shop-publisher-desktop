# Python Shop Publisher Desktop

Public portfolio version of a desktop publishing assistant used for commerce operations workflows.

## What This Project Demonstrates

- Desktop UI delivery with PyQt
- Browser automation with Playwright
- Template-based product transformation workflows
- Integration with a companion backend for account, quota, and content APIs

## Scope

This sanitized copy preserves the UI structure and representative automation code for:

- Account/session handling
- Product content retrieval and transformation
- Template-driven publishing logic
- Desktop packaging-oriented project layout

## Stack

- Python 3
- PyQt5
- Playwright
- Requests
- simplejson

## Public Repo Notes

- Real account caches, customer notes, API domains, and service keys were removed.
- `data/data.ini` is now a safe example configuration.
- Backend endpoints are controlled by environment variables in this public version.

## Environment Variables

- `SHOP_PUBLISHER_BACKEND_DOMAIN`
  Example: `localhost/ddmanager`
- `SHOP_PUBLISHER_DATA_DOMAIN`
  Example: `localhost/feiren`

## Run Notes

1. Install dependencies from `requirements.txt`.
2. Run `playwright install`.
3. Update `data/data.ini` with your local demo values if needed.
4. Start the desktop client via `python 抖店管家.py`.

## Screenshots

![login](assets/screenshots/login.png)
![dashboard](assets/screenshots/dashboard.png)
![addtemplate](assets/screenshots/addtemplate.png)
![upload](assets/screenshots/upload.png)
![cleantask](assets/screenshots/cleantask.png)
