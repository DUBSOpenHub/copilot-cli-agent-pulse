import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from agent_pulse import PulseStore


class PulseStoreSchemaTests(unittest.TestCase):
    def test_fresh_database_adds_event_columns_before_index(self):
        with tempfile.TemporaryDirectory() as home:
            with patch.object(Path, "home", return_value=Path(home)):
                store = PulseStore()
                try:
                    columns = {
                        row[1]
                        for row in store._con.execute("PRAGMA table_info(agent_events)")
                    }
                    indexes = {
                        row[1]
                        for row in store._con.execute("PRAGMA index_list(agent_events)")
                    }
                    self.assertTrue({"outcome", "duration_s"}.issubset(columns))
                    self.assertIn("idx_agent_events_live_lookup", indexes)
                finally:
                    store.close()


if __name__ == "__main__":
    unittest.main()
