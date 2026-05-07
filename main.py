import glob
import time
import pandas as pd

from playwright.sync_api import Playwright, sync_playwright, expect

import subprocess

# chrome_addr = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
# subprocess.Popen(fr'"{chrome_addr}" --remote-debugging-port=9222 --user-data-dir="E:\debugger_chrome"', shell=False)
# time.sleep(2)


def run(playwright: Playwright) -> None:
    global ct
    browser = playwright.chromium.launch(channel='chrome', headless=False, args=['--start-maximized',
                                                                                 '--disable-blink-features=AutomationControlled',
                                                                                 ])

    context = browser.new_context(no_viewport=True, ignore_https_errors=True,storage_state='cache.json')
    context.add_init_script(path='stealth.min.js')
    context.add_init_script("Object.defineProperties(navigator, {webdriver:{get:()=>false}});")
    context.add_init_script(
        "const newProto = navigator.__proto__; delete newProto.webdriver; navigator.__proto__ = newProto;")
    page = context.new_page()

    # browser = playwright.chromium.connect_over_cdp('http://localhost:9222')
    # context = browser.contexts[0]
    # page = context.pages[0]
    page.goto('https://fxg.jinritemai.com/login/common')
    page.wait_for_selector('//h1[@id="fxg-pc-header-title"]',timeout=60*60*1000)
    context.storage_state(path='cache.json')
    print('11111')

    page.close()
    context.close()
    browser.close()

start = ''
ct = 0
if __name__ == '__main__':
    with sync_playwright() as playwright:
        run(playwright)
