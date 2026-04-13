from behave import given, when, then   # Import BDD step decorators to map Gherkin steps
from pages.login_page import LoginPage   # Import Page Object class for login actions

@given('user is on login page')   # Maps "Given" step from feature file
def step_open(context):
    context.login_page = LoginPage(context.page)   # Create LoginPage object using Playwright page
    context.login_page.open()   # Open login page URL

@when('user enters username "{username}" and password "{password}"')   # Maps "When" step with parameters
def step_login(context, username, password):
    context.login_page.login(username, password)   # Perform login action using provided credentials

@then('user should see dashboard')   # Maps "Then" step for validation
def step_verify(context):
    assert context.login_page.is_dashboard_visible()   # Verify user is on dashboard (assert condition)