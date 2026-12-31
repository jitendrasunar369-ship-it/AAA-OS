import unittest

from aaa_ai.agents import build_default_agents
from aaa_ai.automation import AutomationRuntime
from aaa_ai.system_agent import build_system_tools
from aaa_ai.workflow import Task, TaskStatus, WorkflowEngine


class WorkflowEngineTests(unittest.TestCase):
    def setUp(self):
        self.tools = build_system_tools()
        self.engine = WorkflowEngine(self.tools)

    def test_runs_allowlisted_task(self):
        task = Task("status", "system-assistant", "system.status", "Read system status")
        self.engine.submit("wf-status", [task])
        result = self.engine.run("wf-status")
        self.assertEqual(result.status, TaskStatus.SUCCEEDED)
        self.assertEqual(task.status, TaskStatus.SUCCEEDED)
        self.assertIn("platform", task.result)

    def test_rejects_unregistered_tool_before_execution(self):
        task = Task("bad", "system-assistant", "shell.execute", "Run a command")
        with self.assertRaises(ValueError):
            self.engine.submit("wf-bad", [task])

    def test_rejects_duplicate_workflow_and_task_ids(self):
        task = Task("same", "system-assistant", "system.status", "Read status")
        self.engine.submit("wf-one", [task])
        with self.assertRaises(ValueError):
            self.engine.submit("wf-one", [task])
        other = WorkflowEngine(self.tools)
        with self.assertRaises(ValueError):
            other.submit("wf-duplicate-task", [task, task])

    def test_cancel_marks_pending_tasks(self):
        task = Task("status", "system-assistant", "system.status", "Read status")
        self.engine.submit("wf-cancel", [task])
        self.engine.cancel("wf-cancel")
        self.assertEqual(task.status, TaskStatus.CANCELLED)


class AutomationRuntimeTests(unittest.TestCase):
    def setUp(self):
        self.runtime = AutomationRuntime(
            build_default_agents(),
            WorkflowEngine(build_system_tools()),
        )

    def test_supported_intent_runs_agent_workflow(self):
        response = self.runtime.handle("system status")
        self.assertIsNotNone(response.workflow)
        self.assertEqual(response.workflow.status, TaskStatus.SUCCEEDED)

    def test_unsupported_intent_does_not_run_tools(self):
        response = self.runtime.handle("clean up my disk")
        self.assertIsNone(response.workflow)
        self.assertIn("No tools were executed", response.message)
        self.assertTrue(response.agents)

    def test_empty_request(self):
        self.assertEqual(self.runtime.handle(" ").message, "Please enter a request.")


if __name__ == "__main__":
    unittest.main()
