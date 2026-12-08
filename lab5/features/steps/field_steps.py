import json

from behave import given, then, when

from lab3.lab_python_fp.field import field


@given("есть товары из каталога")
def make_catalog(context):
    context.goods = [{"title": "Ковер", "price": 0}, {"title": "Диван", "price": None}, {}]


@when('выбираются поля "{keys}"')
def choose_fields(context, keys):
    context.result = list(field(context.goods, *keys.split(",")))


@then("получается результат '{expected}'")
def check_result(context, expected):
    assert context.result == json.loads(expected), context.result
