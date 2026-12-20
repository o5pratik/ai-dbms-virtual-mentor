"""Give each test class a fresh copy of the built-in schema, isolated from local data."""

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from backend import database


class IsolatedDatabaseTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        folder = Path(tmp.name)
        for module, name, value in (
            (database, "DATABASE_DIR", folder),
            (database, "DATABASE_PATH", folder / "test.db"),
        ):
            swap = patch.object(module, name, value)
            swap.start()
            cls.addClassCleanup(swap.stop)
