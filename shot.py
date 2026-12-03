from playwright.sync_api import sync_playwright
U="https://bizpilot-ai-48726965875.asia-east1.run.app"
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome')
    for name,w,h in [("desktop",1366,800),("mobile",390,844)]:
        pg=b.new_page(viewport={'width':w,'height':h}); pg.goto(U,wait_until='networkidle'); pg.wait_for_timeout(2500)
        pg.screenshot(path=f"docs/dashboard-{name}.png")
        print(name,pg.evaluate("document.documentElement.scrollWidth"))
    pg=b.new_page(viewport={'width':1366,'height':800}); pg.goto(U,wait_until='networkidle')
    for t,f in [("AI Assistant","assistant"),("Inventory","inventory")]:
        pg.get_by_role("button",name=t).first.click(); pg.wait_for_timeout(1500); pg.screenshot(path=f"docs/{f}.png")
