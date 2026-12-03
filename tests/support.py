"""Synthetic fixtures and fixed target validation for the connectivity experiment."""

SYNTHETIC_NAMES = (
    "Anna Testperson",
    "Jörg Müller-Test",
    "Élodie Dubois-Test",
    "Łukasz Kowalski-Test",
    "O'Connor-Test",
    "Groß-Test",
    "王小明-Test",
)
HTML_NAME = "<script>alert(1)</script>"

TEST_HOST = "127.0.0.1"
TEST_PORT = 5433
TEST_DATABASE = "lifetree_test"
TEST_USER = "lifetree_test_app"


def validate_test_identity(identity):
    expected = (TEST_DATABASE, TEST_USER, TEST_USER, TEST_HOST, TEST_PORT)
    if identity != expected:
        raise RuntimeError("Unexpected database connection identity; test aborted.")
