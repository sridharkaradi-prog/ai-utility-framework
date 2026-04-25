import unittest

from tools.registry import ToolRegistry
from core.exceptions import ToolError


class TestToolRegistry(unittest.TestCase):
    def test_execute_missing_tool_raises(self):
        reg = ToolRegistry()
        with self.assertRaises(ToolError):
            reg.execute("missing", {})


if __name__ == "__main__":
    unittest.main()
