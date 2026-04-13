class LoginPage:   # Page Object class representing the Login page

    def __init__(self, page):
        self.page = page   # Store Playwright page instance

    def open(self):
        self.page.goto("https://practicetestautomation.com/practice-test-login/")   # Open real login page

    def login(self, username, password):
        self.page.fill("#username", username)   # Enter username
        self.page.fill("#password", password)   # Enter password
        self.page.click("#submit")   # Click login button

    def is_dashboard_visible(self):
        # Validate successful login using page text (best practice)
        return self.page.locator("h1").inner_text() == "Logged In Successfully"