from playwright.sync_api import sync_playwright   # Import Playwright sync API to control browser

def before_all(context):
    context.playwright = sync_playwright().start()   # Start Playwright engine before all tests

def before_scenario(context, scenario):
    context.browser = context.playwright.chromium.launch(headless=False)   # Launch browser for each scenario
    context.page = context.browser.new_page()   # Open a new browser tab/page for test actions

def after_scenario(context, scenario):
    context.browser.close()   # Close browser after each scenario to clean up

def after_all(context):
    context.playwright.stop()   # Stop Playwright engine after all tests finish

# before_all → Start Playwright once
# before_scenario → Open browser for each test
# after_scenario → Close browser after test
# after_all → Stop everything