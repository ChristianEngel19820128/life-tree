"""Explicitly invoked tests against the dedicated local PostgreSQL test database."""

import os
import unittest
from contextlib import nullcontext
from unittest.mock import patch
from uuid import UUID

import psycopg
from markupsafe import escape

from source.lifetree.app import app
from tests.support import (
    HTML_NAME, SYNTHETIC_NAMES, TEST_DATABASE, TEST_HOST, TEST_PORT, TEST_USER,
    validate_test_identity,
)


class DatabaseIntegrationTests(unittest.TestCase):
    def setUp(self):
        password = os.environ.get("LIFETREE_TEST_PASSWORD")
        if not password:
            self.fail("Set LIFETREE_TEST_PASSWORD explicitly for integration tests.")
        # Explicit target parameters: never use the application's default PG* target.
        self.db = psycopg.connect(
            host=TEST_HOST, hostaddr=TEST_HOST, port=TEST_PORT,
            dbname=TEST_DATABASE, user=TEST_USER, password=password,
            connect_timeout=5, client_encoding="UTF8", options="",
        )
        self.addCleanup(self.db.close)
        identity = self.db.execute(
            "SELECT current_database(), current_user, session_user, "
            "host(inet_server_addr()), inet_server_port()"
        ).fetchone()
        validate_test_identity(identity)
        self.assertFalse(self.db.autocommit)
        self.assertEqual(self.db.execute("SELECT count(*) FROM public.person").fetchone(), (0,),
                         "Test table must be empty; no automatic deletion is performed.")
        self.addCleanup(self.rollback_and_check)

    def rollback_and_check(self):
        self.db.rollback()
        self.assertEqual(self.db.execute("SELECT count(*) FROM public.person").fetchone(), (0,))
        self.db.rollback()

    def test_application_insert_and_list(self):
        # The real driver executes the application's queries on this guarded connection.
        # nullcontext leaves transaction ownership with the test, not the Flask routes.
        names = (*SYNTHETIC_NAMES, HTML_NAME)
        with patch.dict(app.config, {"TESTING": True}), patch(
            "source.lifetree.app.connect_db", return_value=nullcontext(self.db)
        ):
            client = app.test_client()
            self.assertEqual(client.get("/").status_code, 200)
            with client.session_transaction() as session:
                token = session["csrf_token"]
            for name in names:
                response = client.post("/", data={"name": name, "csrf_token": token})
                self.assertEqual(response.status_code, 303)
            response = client.get("/")
            self.assertEqual(response.status_code, 200)
            page = response.get_data(as_text=True)
            for name in names:
                self.assertIn(f"<li>{escape(name)}</li>", page)
            self.assertNotIn(HTML_NAME, page)

        rows = self.db.execute("SELECT id, name FROM public.person").fetchall()
        self.assertCountEqual([row[1] for row in rows], names)
        self.assertTrue(all(isinstance(row[0], UUID) for row in rows))
        self.assertEqual(len({row[0] for row in rows}), len(names))

    def test_utf8_connection(self):
        self.assertEqual(self.db.execute("SHOW server_encoding").fetchone(), ("UTF8",))
        self.assertEqual(self.db.execute("SHOW client_encoding").fetchone(), ("UTF8",))

    def test_restricted_application_role(self):
        privileges = self.db.execute(
            "SELECT has_table_privilege('public.person', 'SELECT'), "
            "has_table_privilege('public.person', 'INSERT'), "
            "has_table_privilege('public.person', 'UPDATE'), "
            "has_table_privilege('public.person', 'DELETE'), "
            "has_schema_privilege('public', 'CREATE')"
        ).fetchone()
        self.assertEqual(privileges, (True, True, False, False, False))
        for statement in (
            "UPDATE public.person SET name = 'permission probe' WHERE false",
            "DELETE FROM public.person WHERE false",
            "CREATE TABLE public.permission_probe (id integer)",
        ):
            with self.subTest(statement=statement):
                # The outer transaction was opened by the read-only setup queries.
                # A nested transaction is a savepoint, so a denied statement does
                # not invalidate the other tests or the rollback cleanup.
                with self.assertRaises(psycopg.errors.InsufficientPrivilege):
                    with self.db.transaction():
                        self.db.execute(statement)
