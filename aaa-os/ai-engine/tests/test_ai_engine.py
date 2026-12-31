import unittest

from aaa_ai.coordinator import Coordinator
from aaa_ai.system_agent import build_system_tools
from aaa_ai.tools import Tool, ToolRegistry


class ToolRegistryTests(unittest.TestCase):
    def test_rejects_non_read_only_tool(self):
        registry = ToolRegistry()
        with self.assertRaises(ValueError):
            registry.register(Tool("unsafe", "not allowed", lambda: {}, read_only=False))

    def test_rejects_unknown_tool(self):
        with self.assertRaises(KeyError):
            build_system_tools().call("shell.execute")


class CoordinatorTests(unittest.TestCase):
    def setUp(self):
        self.coordinator = Coordinator(build_system_tools())

    def test_routes_system_status_to_system_agent(self):
        result = self.coordinator.handle("system status")
        self.assertEqual(result.agent, "system-assistant")
        self.assertIn("platform", result.data)

    def test_unknown_request_does_not_execute_tools(self):
        result = self.coordinator.handle("delete my files")
        self.assertEqual(result.agent, "coordinator")
        self.assertIn("available_tools", result.data)

    def test_empty_request_is_handled(self):
        result = self.coordinator.handle("  ")
        self.assertEqual(result.summary, "Please enter a request.")


if __name__ == "__main__":
    unittest.main()
