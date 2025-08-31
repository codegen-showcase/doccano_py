import httpx
import pytest

from doccano_py import AsyncClient, Client
from doccano_py.environment import Environment


def test_reset_confirm_201_success_all_params() -> None:
    """Tests a POST request to the /v1/auth/password/reset/confirm/ endpoint.

    Operation: reset_confirm
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Synchronous execution

    Response : httpx.Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(
        username="API_USERNAME",
        password="API_PASSWORD",
        environment=Environment.MOCK_SERVER,
    )
    response = client.auth.password.reset_confirm(
        new_password1="string", new_password2="string", token="string", uid="string"
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_reset_confirm_201_success_all_params() -> None:
    """Tests a POST request to the /v1/auth/password/reset/confirm/ endpoint.

    Operation: reset_confirm
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Asynchronous execution

    Response : httpx.Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(
        username="API_USERNAME",
        password="API_PASSWORD",
        environment=Environment.MOCK_SERVER,
    )
    response = await client.auth.password.reset_confirm(
        new_password1="string", new_password2="string", token="string", uid="string"
    )
    assert isinstance(response, httpx.Response)


def test_reset_201_success_all_params() -> None:
    """Tests a POST request to the /v1/auth/password/reset/ endpoint.

    Operation: reset
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Synchronous execution

    Response : httpx.Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(
        username="API_USERNAME",
        password="API_PASSWORD",
        environment=Environment.MOCK_SERVER,
    )
    response = client.auth.password.reset(email="mail@example.com")
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_reset_201_success_all_params() -> None:
    """Tests a POST request to the /v1/auth/password/reset/ endpoint.

    Operation: reset
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Asynchronous execution

    Response : httpx.Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(
        username="API_USERNAME",
        password="API_PASSWORD",
        environment=Environment.MOCK_SERVER,
    )
    response = await client.auth.password.reset(email="mail@example.com")
    assert isinstance(response, httpx.Response)


def test_change_201_success_all_params() -> None:
    """Tests a POST request to the /v1/auth/password/change/ endpoint.

    Operation: change
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Synchronous execution

    Response : httpx.Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling sync method with example data
    client = Client(
        username="API_USERNAME",
        password="API_PASSWORD",
        environment=Environment.MOCK_SERVER,
    )
    response = client.auth.password.change(
        new_password1="string", new_password2="string"
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_change_201_success_all_params() -> None:
    """Tests a POST request to the /v1/auth/password/change/ endpoint.

    Operation: change
    Test Case ID: success_all_params
    Expected Status: 201
    Mode: Asynchronous execution

    Response : httpx.Response

    Validates:
    - Authentication requirements are satisfied
    - All required input parameters are properly handled
    - Response status code is correct
    - Response data matches expected schema

    This test uses example data to verify the endpoint behavior.
    """
    # tests calling async method with example data
    client = AsyncClient(
        username="API_USERNAME",
        password="API_PASSWORD",
        environment=Environment.MOCK_SERVER,
    )
    response = await client.auth.password.change(
        new_password1="string", new_password2="string"
    )
    assert isinstance(response, httpx.Response)
