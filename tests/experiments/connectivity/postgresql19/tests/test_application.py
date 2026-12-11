"""Application tests without a live database."""

import unittest
from unittest.mock import patch

import psycopg
from markupsafe import escape

from source.lifetree.app import app
from tests.support import HTML_NAME, SYNTHETIC_NAMES, validate_test_identity


class ApplicationTests(unittest.TestCase):
    def setUp(self):
        config = patch.dict(app.config, {"TESTING": True})
        config.start()
        self.addCleanup(config.stop)
        self.client = app.test_client()
        connection = patch("source.lifetree.app.connect_db")
        self.connect = connection.start()
        self.addCleanup(connection.stop)
        self.db = self.connect.return_value.__enter__.return_value
        self.db.execute.return_value.fetchall.return_value = []

    def token(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        with self.client.session_transaction() as session:
            token = session["csrf_token"]
        self.db.execute.reset_mock()
        self.connect.reset_mock()
        return token

    def test_empty_list(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Es sind noch keine Personen erfasst.", response.get_data(as_text=True))

    def test_synthetic_names_parameterized(self):
        token = self.token()
        for name in SYNTHETIC_NAMES:
            with self.subTest(name=name):
                self.db.execute.reset_mock()
                response = self.client.post("/", data={"name": name, "csrf_token": token})
                self.assertEqual(response.status_code, 303)
                self.db.execute.assert_called_once_with(
                    "INSERT INTO public.person (name) VALUES (%s)", (name,)
                )

    def test_surrounding_whitespace_trimmed(self):
        token = self.token()
        response = self.client.post("/", data={"name": "  Anna Testperson  ", "csrf_token": token})
        self.assertEqual(response.status_code, 303)
        self.db.execute.assert_called_once_with(
            "INSERT INTO public.person (name) VALUES (%s)", ("Anna Testperson",)
        )

    def test_invalid_names_rejected_without_insert(self):
        token = self.token()
        for name in ("", "   ", "Test\x00Name"):
            with self.subTest(name=name):
                self.db.execute.reset_mock()
                response = self.client.post("/", data={"name": name, "csrf_token": token})
                self.assertEqual(response.status_code, 400)
                self.db.execute.assert_called_once_with(
                    "SELECT name FROM public.person ORDER BY name, id"
                )

    def test_missing_and_invalid_csrf_rejected_without_database_access(self):
        self.token()
        for form in ({"name": "Anna Testperson"},
                     {"name": "Anna Testperson", "csrf_token": "invalid"}):
            with self.subTest(form=form):
                response = self.client.post("/", data=form)
                self.assertEqual(response.status_code, 400)
                self.connect.assert_not_called()

    def test_list_escapes_markup_and_preserves_unicode(self):
        names = (*SYNTHETIC_NAMES, HTML_NAME)
        self.db.execute.return_value.fetchall.return_value = [(name,) for name in names]
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        page = response.get_data(as_text=True)
        for name in names:
            self.assertIn(f"<li>{escape(name)}</li>", page)
        self.assertNotIn(HTML_NAME, page)

    def test_database_failure_returns_503(self):
        self.connect.side_effect = psycopg.OperationalError("synthetic connection failure")
        with self.assertLogs(app.logger, level="WARNING"):
            response = self.client.get("/")
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("synthetic connection failure", response.get_data(as_text=True))


class TestTargetGuardTests(unittest.TestCase):
    def test_expected_identity_accepted(self):
        validate_test_identity(
            ("lifetree_test", "lifetree_test_app", "lifetree_test_app", "127.0.0.1", 5433)
        )

    def test_each_identity_mismatch_rejected(self):
        expected = ("lifetree_test", "lifetree_test_app", "lifetree_test_app", "127.0.0.1", 5433)
        for index, wrong in enumerate(
            ("lifetree_dev", "lifetree_dev_app", "postgres", "192.0.2.1", 5432)
        ):
            with self.subTest(index=index):
                identity = list(expected)
                identity[index] = wrong
                with self.assertRaises(RuntimeError):
                    validate_test_identity(tuple(identity))
