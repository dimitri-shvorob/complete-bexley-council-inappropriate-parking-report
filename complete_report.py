from playwright.sync_api import sync_playwright
import yaml
from pathlib import Path

try:
    PROJECT_DIR = Path(__file__).resolve().parent
except NameError:
    # __file__ is unavailable when code is entered directly into a REPL
    PROJECT_DIR = Path.cwd()
    
with open(PROJECT_DIR / "report_data.yml", "r") as f:
    data = yaml.safe_load(f)

with open(PROJECT_DIR / "secrets.yml", "r") as f:
    secrets = yaml.safe_load(f)    

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=False)
    page = browser.new_page()
    page.goto("https://www.bexley.gov.uk/services/parking-transport-and-streets/report-a-vehicle-parked-incorrectly-form")
    
    page.get_by_role("button", name="Accept all cookies").click()
    page.get_by_role("button", name="Start").click()
    
    page.locator("#edit-radio-parked-red-or-private-no").click()
    page.get_by_role("button", name="Continue").click()
    
    page.locator("#edit-fieldset-are-you-reporting-a-single-vehicle-or-multiple-vehicles-single-vehicle").click()
    page.get_by_role("button", name="Continue").click()
    
    page.locator("#edit-text-reg").fill(data["reg"])
    page.get_by_role("button", name="Continue").click()
        
    page.locator("#edit-where-is-the-vehicle-parked").fill(data["address"])
    page.get_by_role("button", name="Continue").click()    
    
    page.locator("#edit-radio-how-vehicle-parked-radios-on-a-footpath").click()
    page.get_by_role("button", name="Continue").click()    
        
    page.locator("#edit-would-you-like-to-upload-a-photo-of-the-vehicle-s-no").click()
    page.get_by_role("button", name="Continue").click()    
    
    page.locator("#edit-first-name").fill(secrets["first_name"])    
    page.locator("#edit-last-name").fill(secrets["last_name"])
    page.get_by_role("button", name="Continue").click()    
    
    page.locator("#edit-address-postal-code").fill(secrets["postcode"])    
    page.get_by_role("button", name="Find address").click()    
    
    page.get_by_role("combobox", name="Select an address").select_option(secrets["address"])
    page.get_by_role("button", name="Continue").click()    
    
    page.locator("#edit-check-email").click()
    page.locator("#edit-email-address").fill(secrets["email"])    
    page.get_by_role("button", name="Check your answers").click()    
    
    page.get_by_role("button", name="Send my report").click()    
    
    browser.close()

