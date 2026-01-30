from behave import given, when, then
import requests
import random
import string
from pytest import raises
import time


@given('the API endpoint is "{api_url}"')
def step_impl(context, api_url):
    context.api_url = api_url

@when('I register a new user with random credentials via API')
def step_impl(context):
    suffix = ''.join(random.choices(string.ascii_lowercase + string.digits, k=5))
    context.username = f"pao_user_{suffix}"
    context.password = "test1234"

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
    context.driver.get("https://www.demoblaze.com/index.html")

@when('I log in with the new credentials on the web')
def step_impl(context):
    
    time.sleep(1)

