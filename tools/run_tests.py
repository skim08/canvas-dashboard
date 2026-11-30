"""Runs the browser tests (src/tests/index.html) in headless Chrome and prints the result.
Used by GitHub Actions on every push, and handy locally.

Usage:  /usr/bin/python3 tools/run_tests.py      exit code 0 when every test passes"""
import os, re, shutil, socket, subprocess, sys, tempfile, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CANDIDATES = [os.environ.get("CHROME", ""), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", shutil.which("google-chrome") or "", shutil.which("google-chrome-stable") or "", shutil.which("chromium") or "", shutil.which("chromium-browser") or ""]


def main():
    chrome = next((c for c in CANDIDATES if c and os.path.exists(c)), None)
    if not chrome:
        sys.exit("Chrome not found (set CHROME to its path).")
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    server = subprocess.Popen([sys.executable, os.path.join(ROOT, "tools", "devserver.py"), str(port), ROOT], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    profile = tempfile.mkdtemp()
    try:
        time.sleep(1)
        args = [chrome, "--headless=new", "--no-first-run", "--no-sandbox", "--disable-gpu", f"--user-data-dir={profile}", "--virtual-time-budget=120000", "--dump-dom", f"http://127.0.0.1:{port}/src/tests/index.html"]
        # The tests are written for a computer on Pacific time (where Neko started), like the
        # sample student's Canvas. GitHub's machines use UTC, so set it explicitly.
        env = {**os.environ, "TZ": "America/Los_Angeles"}
        dom = subprocess.run(args, capture_output=True, text=True, timeout=300, env=env).stdout
    finally:
        server.terminate()
        shutil.rmtree(profile, ignore_errors=True)
    summary = re.search(r'id="summary"[^>]*>([^<]*)<', dom)
    failures = re.findall(r'class="fail">([^<]*)<', dom)
    text = summary.group(1).strip() if summary else "no result (the tests didn't finish)"
    print(text)
    for f in failures:
        print(" ", f)
    m = re.match(r"(\d+) passed, (\d+) failed", text)
    sys.exit(0 if m and m.group(2) == "0" and int(m.group(1)) > 0 else 1)


if __name__ == "__main__":
    main()
