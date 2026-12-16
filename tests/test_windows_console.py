import io
import os
import subprocess
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from freefall import windows_console as app


def session(*lines):
    output = io.StringIO()
    with patch("builtins.input", side_effect=[*lines, "/quit"]), redirect_stdout(output):
        assert app.console() == 0
    return output.getvalue()


class ConsoleTests(unittest.TestCase):
    def test_multiple_tasks_and_recovery(self):
        with patch.object(app, "demo_worker", side_effect=[False, True, True]) as worker:
            result = session("one", "two")
        self.assertEqual(worker.call_count, 3)
        self.assertEqual(result.count("Restarting"), 1)

    def test_timeout_bounded(self):
        with patch("subprocess.run", side_effect=subprocess.TimeoutExpired("demo", 75)) as run:
            self.assertIn("Demo unavailable", session("/demo"))
        self.assertEqual(run.call_count, 2)
        self.assertEqual(run.call_args.args[0][1:], ["-I", "-B", "-m", "freefall.windows_demo"])

    def test_missing_key_and_cancel(self):
        with patch.object(app, "plan") as plan, patch.object(app, "demo_worker", return_value=True):
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": ""}):
                self.assertIn("Set OPENROUTER_API_KEY", session("/model openrouter:test", "hello"))
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "placeholder"}):
                session("/model openrouter:test", "no", "hello")
            plan.assert_not_called()

    def test_log_privacy_and_no_paid_retry(self):
        with tempfile.TemporaryDirectory() as folder:
            env = {"LOCALAPPDATA": folder, "OPENROUTER_API_KEY": "placeholder"}
            with patch.dict(os.environ, env), patch.object(app, "plan", side_effect=RuntimeError("private error")) as p:
                result = session("/log on", "/model openrouter:vendor/model", "YES", "private request", "/log off")
            p.assert_awaited_once_with("openrouter:vendor/model", "private request")
            log = (Path(folder) / "DeskSaarthi" / "events.log").read_text(encoding="utf-8")
            self.assertIn("openrouter failed", log)
            self.assertNotIn("vendor/model", log)
            self.assertIn("Selected: openrouter:vendor/model", result)
            for secret in ("private", "placeholder"):
                self.assertNotIn(secret, log + result)

    def test_bad_switch_returns_to_demo(self):
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": "placeholder"}):
            with patch.object(app, "plan") as plan, patch.object(app, "demo_worker") as demo:
                session("/model openrouter:test", "YES", "/model unknown:test", "task")
                plan.assert_not_called()
                demo.assert_called_once()

    def test_real_adapter_payloads_without_network(self):
        calls = []

        async def fake_stream(url, **kwargs):
            calls.append((url, kwargs))
            yield {"choices": [{"delta": {"content": "Hello\x1b"}}]}

        with patch("freefall.providers.openai_compatible.sse_json", fake_stream):
            with patch.dict(os.environ, {"OPENROUTER_API_KEY": "placeholder"}):
                result = session("/model ollama:local:1b", "first", "/model openrouter:test", "YES", "second")
        self.assertEqual(result.count("Hello"), 2)
        self.assertNotIn("\x1b", result)
        self.assertEqual(calls[0][0], "http://127.0.0.1:11434/v1/chat/completions")
        self.assertNotIn("authorization", calls[0][1]["headers"])
        self.assertEqual(calls[1][0], "https://openrouter.ai/api/v1/chat/completions")
        self.assertEqual(calls[1][1]["headers"]["authorization"], "Bearer placeholder")
        for (_, request), task in zip(calls, ["first", "second"], strict=True):
            messages = request["payload"]["messages"]
            self.assertEqual(len(messages), 2)
            self.assertEqual(messages[-1], {"role": "user", "content": task})

    def test_doctor_and_missing_files(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            exe = str(root / "brain/python/python.exe")
            with patch("sys.executable", exe), patch.object(app, "demo_worker") as run:
                self.assertFalse(app.doctor())
                run.assert_not_called()
                (root / "bin").mkdir()
                names = ("freefall-windows.exe", "desksaarthi.cmd", "desksaarthi-demo.cmd", "desksaarthi-doctor.cmd")
                for item in names:
                    (root / "bin" / item).touch()
                run.return_value = True
                self.assertTrue(app.doctor())
                run.assert_called_once()

    def test_eof_and_interrupt(self):
        with patch("sys.argv", ["console"]), redirect_stdout(io.StringIO()):
            for error, code in [(EOFError, 0), (KeyboardInterrupt, 130)]:
                with patch("builtins.input", side_effect=error):
                    self.assertEqual(app.main(), code)
