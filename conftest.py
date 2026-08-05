from playwright.sync_api import sync_playwright
import pytest

@pytest.fixture
def page():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)

       # context = browser.new_context(
          #  record_video_dir="videos/",
           # record_video_size={"width": 1280, "height": 720}
        #)

        page = browser.new_page()

        yield page

        #context.close()   # Important! Saves the video
        browser.close()