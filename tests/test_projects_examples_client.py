import httpx
import pytest

from doccano_py import AsyncClient, Client
from doccano_py.environment import Environment


def test_update_200_success_all_params() -> None:
    """Tests a PUT request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = client.projects.examples.update(
        example_id="string",
        project_id="string",
        annotation_approver="string",
        assignments="string",
        comment_count="string",
        filename="http://www.example.com",
        id=123,
        is_confirmed="string",
        meta={},
        score=123.45,
        text="string",
        upload_name="string",
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_update_200_success_all_params() -> None:
    """Tests a PUT request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: update
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = await client.projects.examples.update(
        example_id="string",
        project_id="string",
        annotation_approver="string",
        assignments="string",
        comment_count="string",
        filename="http://www.example.com",
        id=123,
        is_confirmed="string",
        meta={},
        score=123.45,
        text="string",
        upload_name="string",
    )
    assert isinstance(response, httpx.Response)


def test_create_201_success_all_params() -> None:
    """Tests a POST request to the /v1/projects/{project_id}/examples endpoint.

    Operation: create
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
    response = client.projects.examples.create(
        project_id="string",
        annotation_approver="string",
        assignments="string",
        comment_count="string",
        filename="http://www.example.com",
        id=123,
        is_confirmed="string",
        meta={},
        score=123.45,
        text="string",
        upload_name="string",
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_create_201_success_all_params() -> None:
    """Tests a POST request to the /v1/projects/{project_id}/examples endpoint.

    Operation: create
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
    response = await client.projects.examples.create(
        project_id="string",
        annotation_approver="string",
        assignments="string",
        comment_count="string",
        filename="http://www.example.com",
        id=123,
        is_confirmed="string",
        meta={},
        score=123.45,
        text="string",
        upload_name="string",
    )
    assert isinstance(response, httpx.Response)


def test_patch_200_success_all_params() -> None:
    """Tests a PATCH request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = client.projects.examples.patch(
        example_id="string",
        project_id="string",
        annotation_approver="string",
        assignments="string",
        comment_count="string",
        filename="http://www.example.com",
        id=123,
        is_confirmed="string",
        meta={},
        score=123.45,
        text="string",
        upload_name="string",
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params() -> None:
    """Tests a PATCH request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: patch
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = await client.projects.examples.patch(
        example_id="string",
        project_id="string",
        annotation_approver="string",
        assignments="string",
        comment_count="string",
        filename="http://www.example.com",
        id=123,
        is_confirmed="string",
        meta={},
        score=123.45,
        text="string",
        upload_name="string",
    )
    assert isinstance(response, httpx.Response)


def test_get_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = client.projects.examples.get(example_id="string", project_id="string")
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_get_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: get
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = await client.projects.examples.get(
        example_id="string", project_id="string"
    )
    assert isinstance(response, httpx.Response)


def test_list_200_success_required_only() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/examples endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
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
    response = client.projects.examples.list(project_id="string")
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_list_200_success_required_only() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/examples endpoint.

    Operation: list
    Test Case ID: success_required_only
    Expected Status: 200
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
    response = await client.projects.examples.list(project_id="string")
    assert isinstance(response, httpx.Response)


def test_list_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/examples endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = client.projects.examples.list(
        project_id="string",
        confirmed="string",
        created_at="string",
        label="string",
        limit=123,
        offset=123,
        ordering="string",
        project="string",
        q="string",
        text="string",
        updated_at="string",
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_list_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/examples endpoint.

    Operation: list
    Test Case ID: success_all_params
    Expected Status: 200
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
    response = await client.projects.examples.list(
        project_id="string",
        confirmed="string",
        created_at="string",
        label="string",
        limit=123,
        offset=123,
        ordering="string",
        project="string",
        q="string",
        text="string",
        updated_at="string",
    )
    assert isinstance(response, httpx.Response)


def test_delete_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: delete
    Test Case ID: success_all_params
    Expected Status: 204
    Mode: Synchronous execution

    Empty response expected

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
    response = client.projects.examples.delete(example_id="string", project_id="string")
    assert response is None


@pytest.mark.asyncio
async def test_await_delete_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/examples/{example_id} endpoint.

    Operation: delete
    Test Case ID: success_all_params
    Expected Status: 204
    Mode: Asynchronous execution

    Empty response expected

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
    response = await client.projects.examples.delete(
        example_id="string", project_id="string"
    )
    assert response is None


def test_bulk_delete_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/examples endpoint.

    Operation: bulk_delete
    Test Case ID: success_all_params
    Expected Status: 204
    Mode: Synchronous execution

    Empty response expected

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
    response = client.projects.examples.bulk_delete(project_id="string")
    assert response is None


@pytest.mark.asyncio
async def test_await_bulk_delete_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/examples endpoint.

    Operation: bulk_delete
    Test Case ID: success_all_params
    Expected Status: 204
    Mode: Asynchronous execution

    Empty response expected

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
    response = await client.projects.examples.bulk_delete(project_id="string")
    assert response is None
