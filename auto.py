from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.webkit.launch(headless=False, slow_mo=500)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://testapp.idejongkok.com")
    print(page.title())
    page.locator('//*[@id="email"]').fill('fadhilaratest@gmail.com')
    page.locator('//*[@id="password"]').fill('test1234')
    page.locator('//*[@type="submit"]').click()
    page.wait_for_selector('.text-sm.text-gray-600')
    text = page.inner_text('.text-sm.text-gray-600')
    assert text == "Welcome, fadhilaratest@gmail.com", f"Teks tidak sesuai: {text}"
    print("Login & verifikasi berhasil!")
    browser.close()