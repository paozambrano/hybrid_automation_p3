from behave import given, when, then
import requests
import random
import string
from pytest import raises
from pages.login_page import LoginPage
import time


@given('the API endpoint is "{api_url}"')
def step_impl(context, api_url):
    context.api_url = api_url

@when('I register a new user with random credentials via API')
def step_impl(context):
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=5))
    context.username = f"pao_user_{suffix}"
    context.password = "123456"

    url = f"{context.api_url}/signup"
    payload = {
        "username": context.username,
        "password": context.password
    }
    context.response = requests.post(url, json=payload)

    assert context.response.status_code == 200
    print(f"Usuario creado por API: {context.username}")

@when ('I navigate to the Demoblaze login page')
def step_impl(context):
    time.sleep(2)
    context.driver.get("https://www.demoblaze.com/index.html")

@when('I log in with the new credentials')
def step_impl(context):
    context.login_page = LoginPage(context.driver)
    context.login_page.login_user(context.username, context.password)

@then('I should see "Welcome {name_part}" in the navigation bar')
def step_impl(context, name_part):
    welcome_text = context.login_page.get_welcome_text()
    expected_text = f"Welcome {context.usermame}"

    assert welcome_text == expected_text, f"Esperaba {expected_text} pero vi {welcome_text}"
