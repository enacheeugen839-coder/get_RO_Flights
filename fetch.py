import json
from camoufox.sync_api import Camoufox

AIRPORTS = ("henri-coanda", "baneasa")

with Camoufox(headless=True) as browser:
    for airport in AIRPORTS:
        url = f"https://bucharestairports.ro/wp-json/fds/v1/flights?airport={airport}&language=ro"
        page = browser.new_page()
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=60000)
            page.wait_for_timeout(5000)
            data = page.evaluate("() => JSON.parse(document.body.innerText)")
            filename = f"flights_{airport}.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
            print(f"Saved {airport}: {len(data)} flights -> {filename}")
        except Exception as e:
            print(f"Failed {airport}: {e}")
        finally:
            page.close()
