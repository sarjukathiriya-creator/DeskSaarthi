"""One-shot offline Windows self-test. No persistent service or user configuration."""

import asyncio
import sys
from pathlib import Path

from websockets.asyncio.server import serve


async def run_client(client, url, timeout=45):
    process = await asyncio.create_subprocess_exec(
        str(client),
        "--brain",
        url,
        "--fake",
        "--mode",
        "dry-run",
        "--text",
        "Show me a dry run",
        stdin=asyncio.subprocess.DEVNULL,
        stdout=asyncio.subprocess.PIPE,
    )
    try:
        async with asyncio.timeout(timeout):
            output, _ = await process.communicate()
    finally:
        if process.returncode is None:
            try:
                process.kill()
            except ProcessLookupError:
                pass
            await process.wait()
    print(output.decode("utf-8", errors="replace"), end="")
    if process.returncode:
        raise RuntimeError(f"Windows client exited with code {process.returncode}")
    if b"ok=false" in output or b"ok=true" not in output or b"This is a dry run" not in output:
        raise RuntimeError("The client did not complete the expected offline demo")


async def demo(client):
    if not client.is_file():
        raise FileNotFoundError(f"Missing Windows client at {client}. Repair the installation.")
    from .config import Config
    from .server import Hub

    # Construct defaults directly. Never load saved keys, provider or Drive settings.
    hub = Hub(Config(provider="fake:demo", decider="local", dry_run=True))
    await run_session(client, hub.websocket)


async def run_session(client, handler):
    # Keep the bound socket throughout the run. There is no probe/rebind race,
    # no connection to an existing brain and no control endpoint to clean up.
    async with serve(handler, "127.0.0.1", 0, origins=[None], max_size=8 << 20, close_timeout=2) as server:
        port = server.sockets[0].getsockname()[1]
        print(f"Offline demo on 127.0.0.1:{port} (simulated desktop, dry run)", flush=True)
        await run_client(client, f"ws://127.0.0.1:{port}/v1/session")


def main():
    root = Path(sys.executable).resolve().parents[2]
    try:
        asyncio.run(demo(root / "bin" / "freefall-windows.exe"))
    except KeyboardInterrupt:
        print("Demo interrupted.", file=sys.stderr)
        return 130
    except TimeoutError:
        print("Demo timed out. Run desksaarthi-demo again to start a fresh session.", file=sys.stderr)
        return 1
    except (ImportError, OSError, RuntimeError) as exc:
        print(f"Demo failed: {exc}", file=sys.stderr)
        return 1
    print("DeskSaarthi offline demo: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
