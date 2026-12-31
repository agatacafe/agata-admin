# Ágata café: administration

A public Streamlit landing page that links to Ágata café's separate applications,
with a Brand guide tab. It follows the same pattern as Elaenia Technologies'
administration portal: it reads public URL settings and local brand assets only,
and needs no credentials, database or business records.

The interface is in Spanish (user-requested 2026-11-22: the users speak only
Spanish), like every Ágata app; this documentation stays in English.

Deployed at https://agatacafe-admi.streamlit.app/ from `agatacafe/agata-admin`,
branch `main`, entry point `app.py`. Use this URL for "Back to administration"
links in Ágata café's other apps.

## Applications

| Card | Repository | Setting |
| --- | --- | --- |
| Sales | `agatacafe/agata-sales` | `SALES_APP_URL` |
| Inventory | `agatacafe/agata-inventory` | `INVENTORY_APP_URL` |
| Reconciliation | `agatacafe/agata-reconciliation` | `RECONCILIATION_APP_URL` |
| Equity and contributions | `agatacafe/agata-equity` | `EQUITY_APP_URL` |
| Staff | `agatacafe/agata-staff` | `STAFF_APP_URL` |

Each card opens its user-confirmed deployment by default (confirmed 2026-11-21; Staff 2026-12-31):

- Sales: https://agatacafe-sales.streamlit.app/
- Inventory: https://agatacafe-inventory.streamlit.app/
- Reconciliation: https://agatacafe-reconciliation.streamlit.app/
- Equity and contributions: https://agatacafe-equity.streamlit.app/
- Staff: https://agata-staff.streamlit.app/

The defaults live in `DEFAULT_URLS` in `app.py`. A setting in
`.streamlit/secrets.toml` or an environment variable overrides one; a blank value
uses the default. Invalid, credential-bearing or non-HTTP(S) URLs keep only that
card disabled.

## Logo

`assets/brand/agata-bean.svg` is a flat vector version of the illustrated
packaging bean: an S-shaped crease, rippled agate layers that follow each half,
thin cream veins and a glossy highlight, in roast, amber, honey, sand and cream.
It is the browser-tab icon and the PDF logo. The headers of the portal and every
Ágata app show the painted packaging bean instead, cut out on a transparent
background as `assets/brand/agata-bean-painted.png` by `scripts/cut_painted_bean.py`
(80 px on desktop, 60 px on phones); it carries its own colours, so it suits both themes. `agata-bean-olive.svg` and
`agata-bean-cream.svg` are one-colour versions for single-ink uses.

The SVGs are generated; change `scripts/make_logo.py` and run
`python scripts/make_logo.py assets/brand` rather than editing them by hand.
The real front sticker (print SVGs at 9 × 7 cm and 7 × 9 cm, and a 600 dpi PNG) and the
Catiguá back label are the packaging artwork in
`assets/brand/reference/`.

## Run locally

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Tests

```powershell
python -m unittest discover -s tests -v
```

Tests use invented URLs and make no network calls.
