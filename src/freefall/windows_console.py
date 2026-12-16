"""Windows text console. Only the isolated, scripted demo starts a desktop client."""

import asyncio
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HELP = """DeskSaarthi | text planning only. No desktop actions.
  /demo                  Run the scripted offline desktop test
  /doctor                Check the installation and run an offline test
  /model ollama:NAME     Use an installed model on 127.0.0.1:11434
  /model openrouter:ID   Select a hosted model (confirmation required)
  /model demo            Return to the offline demo
  /log on or /log off    Toggle local event logging (default off)
  /help or /quit
Type a task with a model selected. Each request is independent.
In demo mode every task plays the same script, ignoring your text."""


def demo_worker():
    # The original demo owns its server and reaps its native child after 45s.
    # A fresh interpreter also isolates a failed server from the prompt loop.
    try:
        result = subprocess.run(
            [sys.executable, "-I", "-B", "-m", "freefall.windows_demo"],
            stdin=subprocess.DEVNULL,
            timeout=75,
            check=False,
        )
        return result.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def offline(retry=True):
    if demo_worker():
        return True
    if not retry:
        return False
    print("Offline test failed. Restarting the demo once with a fresh backend.")
    return demo_worker()


def doctor():
    root = Path(sys.executable).resolve().parents[2]
    print(f"DeskSaarthi doctor | Python {sys.version.split()[0]} | {sys.platform}")
    required = ("freefall-windows.exe", "desksaarthi.cmd", "desksaarthi-demo.cmd", "desksaarthi-doctor.cmd")
    missing = [name for name in required if not (root / "bin" / name).is_file()]
    if missing:
        print("Missing installed files: " + ", ".join(missing) + ". Repair the test MSI.")
        return False
    print("Installed files: OK")
    print("OpenRouter key (optional):", "present" if os.getenv("OPENROUTER_API_KEY") else "absent")
    ok = offline(retry=False)
    print("DeskSaarthi doctor: PASS" if ok else "Offline check failed. Verify the bundled runtime and loopback access.")
    return ok


def select_model(spec):
    if spec == "demo":
        return spec
    if not re.fullmatch(r"(ollama|openrouter):[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,199}", spec):
        print("Use /model demo, /model ollama:NAME or /model openrouter:ID.")
        return None
    if spec.startswith("openrouter:"):
        if not os.getenv("OPENROUTER_API_KEY"):
            print("Set OPENROUTER_API_KEY before launching. Never paste a key into the task prompt.")
            return None
        print("OpenRouter sends each task to a hosted model and may charge your account.")
        if input("Type YES to enable online requests for this session: ").strip() != "YES":
            return None
    else:
        print("Use a locally installed Ollama model. The local server controls any upstream routing.")
    return spec


async def plan(spec, task):
    from .providers import Message
    from .providers._http import aclose_all
    from .providers.openai_compatible import OpenAICompatibleProvider
    from .providers.openrouter import OpenRouterProvider

    vendor, model = spec.split(":", 1)
    # Fixed destinations. Do not forward a generic compatibility key to Ollama.
    if vendor == "ollama":
        provider = OpenAICompatibleProvider(model, None, "http://127.0.0.1:11434/v1", vendor=vendor, think_off=True)
    elif vendor == "openrouter":
        provider = OpenRouterProvider(model, os.environ["OPENROUTER_API_KEY"], "https://openrouter.ai/api/v1")
    else:
        raise ValueError("Unknown provider")
    messages = [
        Message("system", "Suggest concise manual steps. You cannot see the desktop or perform actions."),
        Message("user", task),
    ]
    try:
        async with asyncio.timeout(120):
            reply = "".join([part async for part in provider.stream(messages, max_tokens=600)])
        if not reply.strip():
            raise RuntimeError("Empty response")
        # Render provider output as text, including on terminals with ANSI enabled.
        return "".join(c for c in reply if c.isprintable() or c in "\n\t")
    finally:
        await aclose_all()


def log_event(path, event):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("a", encoding="utf-8") as stream:
            print(datetime.now(timezone.utc).isoformat(), event, file=stream)
        return path
    except OSError:
        print("Cannot write diagnostic events. Logging disabled.")
        return None


def console():
    spec = "demo"
    log = None
    print(HELP)
    while True:
        line = input(f"[{spec}] > ").strip()
        if not line:
            continue
        if line == "/quit":
            return 0
        if line == "/help":
            print(HELP)
            continue
        if line == "/log on":
            folder = os.getenv("LOCALAPPDATA")
            if folder:
                log = log_event(Path(folder) / "DeskSaarthi" / "events.log", "start")
                if log:
                    print(f"Logging event names and times only to {log}")
            else:
                print("LOCALAPPDATA unavailable. Logging disabled.")
            continue
        if line == "/log off":
            log = None
            print("Logging disabled.")
            continue
        if line.startswith("/model "):
            # Fail closed on a typo or cancelled switch, even from an online mode.
            spec = select_model(line[7:].strip()) or "demo"
            print("Selected:", spec)
            continue
        if line == "/doctor":
            event, ok = "doctor", doctor()
        elif line == "/demo" or (spec == "demo" and not line.startswith("/")):
            event, ok = "demo", offline()
            if not ok:
                print("Demo unavailable. Try /doctor.")
        elif line.startswith("/"):
            print("Unknown command. Type /help.")
            continue
        else:
            event = spec.split(":", 1)[0]
            try:
                reply = asyncio.run(plan(spec, line))
            except Exception:
                # Provider error bodies may contain prompts or credentials. Never replay a paid request.
                ok = False
                if event == "ollama":
                    print("Request failed. Check Ollama is running and the model is installed.")
                else:
                    print("Request failed. Check OpenRouter connectivity, model ID, key and credit.")
            else:
                ok = True
                print("Suggested steps (text only):")
                print(reply)
        if log:
            log = log_event(log, event + (" ok" if ok else " failed"))


def main():
    try:
        if sys.argv[1:] == ["--doctor"]:
            return 0 if doctor() else 1
        return console()
    except EOFError:
        return 0
    except KeyboardInterrupt:
        return 130


if __name__ == "__main__":
    sys.exit(main())
