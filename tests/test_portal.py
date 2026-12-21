"""Offline behavior checks; invented URLs only, no network calls."""

import os
from pathlib import Path
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest

from app import DEFAULT_URLS, SERVICES
from scripts.brand import brand_kit
from scripts.portal_config import valid_app_url

APP = str(Path(__file__).resolve().parents[1] / "app.py")
BLANK = {service.setting: "" for service in SERVICES}


class PortalTests(unittest.TestCase):
    def run_app(self, **settings):
        with patch.dict(os.environ, {**BLANK, **settings}):
            return AppTest.from_file(APP, default_timeout=30).run()

    def test_starts_without_secrets(self):
        app = self.run_app()
        self.assertFalse(app.exception)
        self.assertEqual(app.title[0].value, "Ágata café: administración")
        self.assertEqual([s.value for s in app.subheader[:len(SERVICES)]], [s.title for s in SERVICES])
        # Every card with a user-confirmed deployment links to it by default; the others stay disabled.
        confirmed = [s for s in SERVICES if s.setting in DEFAULT_URLS]
        self.assertEqual([(l.proto.label, l.proto.url) for l in app.get("link_button")],
                         [(f"Abrir {s.title}", DEFAULT_URLS[s.setting]) for s in confirmed])
        self.assertEqual([b.label for b in app.button],
                         [f"Abrir {s.title}" for s in SERVICES if s.setting not in DEFAULT_URLS])

    def test_invalid_override_disables_only_its_card(self):
        app = self.run_app(SALES_APP_URL="javascript:alert(1)")
        self.assertFalse(app.exception)
        self.assertEqual([l.proto.label for l in app.get("link_button")],
                         ["Abrir Inventario", "Abrir Conciliación", "Abrir Capital y aportes"])
        self.assertEqual([b.label for b in app.button if b.disabled], ["Abrir Ventas", "Abrir Staff"])

    def test_configured_url_overrides_default(self):
        app = self.run_app(SALES_APP_URL="https://sales.example.com/")
        self.assertFalse(app.exception)
        self.assertEqual(app.get("link_button")[0].proto.url, "https://sales.example.com/")

    def test_rejects_unsafe_urls(self):
        for value in ("javascript:alert(1)", "https://user:pw@example.com", "//example.com", ""):
            self.assertIsNone(valid_app_url(value))

    def test_brand_kit_contains_logos(self):
        import io, zipfile
        names = zipfile.ZipFile(io.BytesIO(brand_kit())).namelist()
        for name in ("agata-bean.svg", "agata-bean-olive.svg", "agata-bean-cream.svg", "guide.json", "agata-bean-painted.png",
                     "reference/Agata_front_9x7cm.svg", "reference/Agata_front_7x9cm.svg",
                     "reference/Agata_front_9x7cm_600dpi.png", "reference/back-label.jpg"):
            self.assertIn(name, names)


if __name__ == "__main__":
    unittest.main()
