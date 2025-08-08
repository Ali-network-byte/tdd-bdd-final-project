from behave import given, when, then
import requests

BASE_URL = "http://localhost:8080"

@given('the service is running')
def step_impl_given_service_running(context):
    pass  # assume it's running

@when('I visit the "/" endpoint')
def step_impl_when_visit_root(context):
    response = requests.get(BASE_URL + "/")
    context.response = response

@then('I should see "Welcome to the Products RESTful Service!"')
def step_impl_then_check_response_text(context):
    assert context.response.status_code == 200
    assert "Welcome to the Products RESTful Service!" in context.response.text
