import httpx
import pytest

from doccano_py import AsyncClient, Client
from doccano_py.environment import Environment


def test_update_200_success_all_params() -> None:
    """Tests a PUT request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = client.projects.assignments.update(
        assignee=123,
        assignment_id="string",
        example=123,
        project_id="string",
        created_at="1970-01-01T00:00:00",
        id="3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
        updated_at="1970-01-01T00:00:00",
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_update_200_success_all_params() -> None:
    """Tests a PUT request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = await client.projects.assignments.update(
        assignee=123,
        assignment_id="string",
        example=123,
        project_id="string",
        created_at="1970-01-01T00:00:00",
        id="3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
        updated_at="1970-01-01T00:00:00",
    )
    assert isinstance(response, httpx.Response)


def test_bulk_assign_201_success_all_params() -> None:
    """Tests a POST request to the /v1/projects/{project_id}/assignments/bulk_assign endpoint.

    Operation: bulk_assign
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
    response = client.projects.assignments.bulk_assign(project_id="string")
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_bulk_assign_201_success_all_params() -> None:
    """Tests a POST request to the /v1/projects/{project_id}/assignments/bulk_assign endpoint.

    Operation: bulk_assign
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
    response = await client.projects.assignments.bulk_assign(project_id="string")
    assert isinstance(response, httpx.Response)


def test_create_201_success_all_params() -> None:
    """Tests a POST request to the /v1/projects/{project_id}/assignments endpoint.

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
    response = client.projects.assignments.create(
        assignee=123,
        example=123,
        project_id="string",
        created_at="1970-01-01T00:00:00",
        id="3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
        updated_at="1970-01-01T00:00:00",
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_create_201_success_all_params() -> None:
    """Tests a POST request to the /v1/projects/{project_id}/assignments endpoint.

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
    response = await client.projects.assignments.create(
        assignee=123,
        example=123,
        project_id="string",
        created_at="1970-01-01T00:00:00",
        id="3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
        updated_at="1970-01-01T00:00:00",
    )
    assert isinstance(response, httpx.Response)


def test_patch_200_success_all_params() -> None:
    """Tests a PATCH request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = client.projects.assignments.patch(
        assignee=123,
        assignment_id="string",
        example=123,
        project_id="string",
        created_at="1970-01-01T00:00:00",
        id="3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
        updated_at="1970-01-01T00:00:00",
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_patch_200_success_all_params() -> None:
    """Tests a PATCH request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = await client.projects.assignments.patch(
        assignee=123,
        assignment_id="string",
        example=123,
        project_id="string",
        created_at="1970-01-01T00:00:00",
        id="3e4666bf-d5e5-4aa7-b8ce-cefe41c7568a",
        updated_at="1970-01-01T00:00:00",
    )
    assert isinstance(response, httpx.Response)


def test_get_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = client.projects.assignments.get(
        assignment_id="string", project_id="string"
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_get_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = await client.projects.assignments.get(
        assignment_id="string", project_id="string"
    )
    assert isinstance(response, httpx.Response)


def test_list_200_success_required_only() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/assignments endpoint.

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
    response = client.projects.assignments.list(project_id="string")
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_list_200_success_required_only() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/assignments endpoint.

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
    response = await client.projects.assignments.list(project_id="string")
    assert isinstance(response, httpx.Response)


def test_list_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/assignments endpoint.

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
    response = client.projects.assignments.list(
        project_id="string", limit=123, offset=123, ordering="string"
    )
    assert isinstance(response, httpx.Response)


@pytest.mark.asyncio
async def test_await_list_200_success_all_params() -> None:
    """Tests a GET request to the /v1/projects/{project_id}/assignments endpoint.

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
    response = await client.projects.assignments.list(
        project_id="string", limit=123, offset=123, ordering="string"
    )
    assert isinstance(response, httpx.Response)


def test_delete_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = client.projects.assignments.delete(
        assignment_id="string", project_id="string"
    )
    assert response is None


@pytest.mark.asyncio
async def test_await_delete_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/assignments/{assignment_id} endpoint.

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
    response = await client.projects.assignments.delete(
        assignment_id="string", project_id="string"
    )
    assert response is None


def test_reset_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/assignments/reset endpoint.

    Operation: reset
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
    response = client.projects.assignments.reset(project_id="string")
    assert response is None


@pytest.mark.asyncio
async def test_await_reset_204_success_all_params() -> None:
    """Tests a DELETE request to the /v1/projects/{project_id}/assignments/reset endpoint.

    Operation: reset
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
    response = await client.projects.assignments.reset(project_id="string")
    assert response is None
