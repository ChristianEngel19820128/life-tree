"""Isolated configuration tests for the connectivity experiment."""

import os
import unittest
from unittest.mock import patch

from source.lifetree.app import connect_db


class ConnectionConfigurationTests(unittest.TestCase):
    def test_existing_defaults(self):
        with patch.dict(os.environ, {}, clear=True):
            with patch("source.lifetree.app.psycopg.connect") as connect:
                self.assertIs(connect_db(), connect.return_value)
                connect.assert_called_once_with(
                    host="127.0.0.1",
                    port="5432",
                    dbname="lifetree",
                    user="lifetree_app",
                    connect_timeout=5,
                )

    def test_reference_environment(self):
        settings = {
            "PGHOST": "127.0.0.1",
            "PGPORT": "5433",
            "PGDATABASE": "lifetree_dev",
            "PGUSER": "lifetree_dev_app",
        }
        with patch.dict(os.environ, settings, clear=True):
            with patch("source.lifetree.app.psycopg.connect") as connect:
                self.assertIs(connect_db(), connect.return_value)
                connect.assert_called_once_with(
                    host="127.0.0.1",
                    port="5433",
                    dbname="lifetree_dev",
                    user="lifetree_dev_app",
                    connect_timeout=5,
                )


if __name__ == "__main__":
    unittest.main()
