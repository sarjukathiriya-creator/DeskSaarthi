import asyncio
import sys
import unittest
from pathlib import Path
from unittest.mock import AsyncMock, Mock, patch
from urllib.parse import urlsplit

from websockets.asyncio.client import connect

from freefall import windows_demo as demo


class WindowsDemoTests(unittest.IsolatedAsyncioTestCase):
    async def test_missing_client(self):
        with self.assertRaisesRegex(FileNotFoundError, "Repair"):
            await demo.demo(Path(__file__) / "missing.exe")

    async def test_listener_lifetime_and_restart(self):
        ports = []

        async def handler(ws):
            await ws.send("ready")

        async def client(_, url):
            endpoint = urlsplit(url)
            self.assertEqual(endpoint.hostname, "127.0.0.1")
            self.assertEqual(endpoint.path, "/v1/session")
            ports.append(endpoint.port)
            async with connect(url, proxy=None) as ws:
                self.assertEqual(await ws.recv(), "ready")
            if len(ports) == 1:
                raise RuntimeError("client failed")

        with patch.object(demo, "run_client", client):
            with self.assertRaisesRegex(RuntimeError, "client failed"):
                await demo.run_session("test", handler)
            await demo.run_session("test", handler)
        self.assertEqual(len(ports), 2)
        for port in ports:
            with self.assertRaises(OSError):
                await asyncio.open_connection("127.0.0.1", port)

    async def test_fixed_arguments_and_output(self):
        process = Mock(returncode=0)
        process.communicate = AsyncMock(return_value=(b"ok=true\nsay: This is a dry run\n", None))
        with patch.object(asyncio, "create_subprocess_exec", return_value=process) as spawn:
            await demo.run_client("test client.exe", "url")
            self.assertEqual(
                spawn.call_args.args,
                ("test client.exe", "--brain", "url", "--fake", "--mode", "dry-run", "--text", "Show me a dry run"),
            )
            process.communicate.return_value = (b"ok=false\n", None)
            with self.assertRaisesRegex(RuntimeError, "expected offline demo"):
                await demo.run_client("client", "url")
            process.returncode = 3
            with self.assertRaisesRegex(RuntimeError, "code 3"):
                await demo.run_client("client", "url")

    async def test_timeout_reaps_child(self):
        spawn = asyncio.create_subprocess_exec
        children = []

        async def sleeping_client(*args, **kwargs):
            child = await spawn(sys.executable, "-c", "import time; time.sleep(30)", **kwargs)
            children.append(child)
            return child

        with patch.object(asyncio, "create_subprocess_exec", sleeping_client):
            with self.assertRaises(TimeoutError):
                await demo.run_client("client", "url", timeout=0.05)
        self.assertIsNotNone(children[0].returncode)
