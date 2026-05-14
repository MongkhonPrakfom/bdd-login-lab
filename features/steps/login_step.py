from behave import *
from login import LoginSystem


@given('the user is on the login page')
def step_given(context):
    context.system = LoginSystem()


@when('the user enters valid username and password')
def step_when_valid(context):
    context.result = context.system.login("admin", "1234")


@then('the user should be redirected to the homepage')
def step_then_success(context):
    assert context.result == "success"


@when('the user enters invalid username and password')
def step_when_invalid(context):
    context.result = context.system.login("wrong", "1111")


@then('an error message should be displayed')
def step_then_failed(context):
    assert context.result == "failed"