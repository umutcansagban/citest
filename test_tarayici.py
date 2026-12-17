from playwright.sync_api import expect, sync_playwright

ADRES = "http://127.0.0.1:5000"


def test_ana_sayfa():
    with sync_playwright() as p:
        tarayici = p.chromium.launch()
        sayfa = tarayici.new_page()
        sayfa.goto(ADRES)
        expect(sayfa).to_have_title("Kütüphane")
        expect(sayfa.get_by_role("heading", name="Kitaplar")).to_be_visible()
        tarayici.close()

def test_kitap_ekle():
    with sync_playwright() as p:
        tarayici = p.chromium.launch()
        sayfa = tarayici.new_page()
        sayfa.goto(ADRES+"/kitap-ekle")
        expect(sayfa).to_have_title("Kütüphane")
        submit_button = sayfa.get_by_role("button", name="Kaydet")
        expect(submit_button)
        tarayici.close()


def test_kitap_ekle_push():
    with sync_playwright() as p:
        tarayici = p.chromium.launch(headless=False)
        sayfa = tarayici.new_page()
        sayfa.goto(ADRES+"/kitap-ekle")
        submit_button = sayfa.get_by_role("button", name="Kaydet")

        baslik_kutusu = sayfa.get_by_label("kitap_label")
        expect(baslik_kutusu)
        baslik_kutusu.fill("Huzur")

        isim_kutusu = sayfa.get_by_label("kitapyazar_label")
        isim_kutusu.fill("Tanpınar")

        submit_button.click()
        expect(sayfa.get_by_text("kitap eklendi")).to_be_visible()
        
        tarayici.close()

import re
from playwright.sync_api import Playwright, sync_playwright, expect


def run(playwright: Playwright) -> None:
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("http://127.0.0.1:5000/")
    page.get_by_role("link", name="Kitap Ekle").click()
    page.get_by_role("textbox", name="kitap_label").click()
    page.get_by_role("textbox", name="kitap_label").fill("deneme")
    page.get_by_role("textbox", name="kitapyazar_label").click()
    page.get_by_role("textbox", name="kitapyazar_label").fill("ayşe")
    page.get_by_role("button", name="Kaydet").click()
    page.goto("http://127.0.0.1:5000/kitap-ekle")
    page.get_by_role("link", name="Kitaplar").click()
    page.get_by_role("link", name="Huzur").first.click()
    

    # ---------------------
    context.close()
    browser.close()


with sync_playwright() as playwright:
    run(playwright)
