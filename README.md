
# doccano API Python SDK

## Overview
doccano API description

#### Synchronous Client

```python
from doccano_py import Client
from os import getenv

client = Client(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
```

#### Asynchronous Client

```python
from doccano_py import AsyncClient
from os import getenv

client = AsyncClient(username=getenv("API_USERNAME"), password=getenv("API_PASSWORD"))
```

## Module Documentation and Snippets

### [auth](doccano_py/resources/auth/README.md)

* [list](doccano_py/resources/auth/README.md#list) - Calls Django logout method and delete the Token object
assigned to the current User object.
* [login](doccano_py/resources/auth/README.md#login) - POST /v1/auth/login/
* [logout](doccano_py/resources/auth/README.md#logout) - Calls Django logout method and delete the Token object
assigned to the current User object.

### [auth.password](doccano_py/resources/auth/password/README.md)

* [change](doccano_py/resources/auth/password/README.md#change) - Calls Django Auth SetPasswordForm save method.
* [reset](doccano_py/resources/auth/password/README.md#reset) - Calls Django Auth PasswordResetForm save method.
* [reset_confirm](doccano_py/resources/auth/password/README.md#reset_confirm) - Password reset e-mail link is confirmed, therefore
this resets the user's password.

### [auth.user](doccano_py/resources/auth/user/README.md)

* [list](doccano_py/resources/auth/user/README.md#list) - Reads and updates UserModel fields
Accepts GET, PUT, PATCH methods.
* [patch](doccano_py/resources/auth/user/README.md#patch) - Reads and updates UserModel fields
Accepts GET, PUT, PATCH methods.
* [update](doccano_py/resources/auth/user/README.md#update) - Reads and updates UserModel fields
Accepts GET, PUT, PATCH methods.

### [fp](doccano_py/resources/fp/README.md)

* [fetch_list](doccano_py/resources/fp/README.md#fetch_list) - GET /v1/fp/fetch/
* [load_list](doccano_py/resources/fp/README.md#load_list) - GET /v1/fp/load/
* [patch](doccano_py/resources/fp/README.md#patch) - PATCH /v1/fp/patch/{chunk_id}
* [process](doccano_py/resources/fp/README.md#process) - POST /v1/fp/process/
* [restore_list](doccano_py/resources/fp/README.md#restore_list) - GET /v1/fp/restore/
* [revert](doccano_py/resources/fp/README.md#revert) - DELETE /v1/fp/revert/

### [me](doccano_py/resources/me/README.md)

* [list](doccano_py/resources/me/README.md#list) - GET /v1/me

### [projects](doccano_py/resources/projects/README.md)

* [bulk_delete](doccano_py/resources/projects/README.md#bulk_delete) - DELETE /v1/projects
* [clone](doccano_py/resources/projects/README.md#clone) - POST /v1/projects/{project_id}/clone
* [create](doccano_py/resources/projects/README.md#create) - POST /v1/projects
* [delete](doccano_py/resources/projects/README.md#delete) - DELETE /v1/projects/{project_id}
* [get](doccano_py/resources/projects/README.md#get) - GET /v1/projects/{project_id}
* [list](doccano_py/resources/projects/README.md#list) - GET /v1/projects
* [patch](doccano_py/resources/projects/README.md#patch) - PATCH /v1/projects/{project_id}
* [update](doccano_py/resources/projects/README.md#update) - PUT /v1/projects/{project_id}

### [projects.assignments](doccano_py/resources/projects/assignments/README.md)

* [bulk_assign](doccano_py/resources/projects/assignments/README.md#bulk_assign) - POST /v1/projects/{project_id}/assignments/bulk_assign
* [create](doccano_py/resources/projects/assignments/README.md#create) - POST /v1/projects/{project_id}/assignments
* [delete](doccano_py/resources/projects/assignments/README.md#delete) - DELETE /v1/projects/{project_id}/assignments/{assignment_id}
* [get](doccano_py/resources/projects/assignments/README.md#get) - GET /v1/projects/{project_id}/assignments/{assignment_id}
* [list](doccano_py/resources/projects/assignments/README.md#list) - GET /v1/projects/{project_id}/assignments
* [patch](doccano_py/resources/projects/assignments/README.md#patch) - PATCH /v1/projects/{project_id}/assignments/{assignment_id}
* [reset](doccano_py/resources/projects/assignments/README.md#reset) - DELETE /v1/projects/{project_id}/assignments/reset
* [update](doccano_py/resources/projects/assignments/README.md#update) - PUT /v1/projects/{project_id}/assignments/{assignment_id}

### [projects.auto_labeling](doccano_py/resources/projects/auto_labeling/README.md)


### [projects.auto_labeling.configs](doccano_py/resources/projects/auto_labeling/configs/README.md)

* [create](doccano_py/resources/projects/auto_labeling/configs/README.md#create) - POST /v1/projects/{project_id}/auto-labeling/configs
* [delete](doccano_py/resources/projects/auto_labeling/configs/README.md#delete) - DELETE /v1/projects/{project_id}/auto-labeling/configs/{config_id}
* [get](doccano_py/resources/projects/auto_labeling/configs/README.md#get) - GET /v1/projects/{project_id}/auto-labeling/configs/{config_id}
* [list](doccano_py/resources/projects/auto_labeling/configs/README.md#list) - GET /v1/projects/{project_id}/auto-labeling/configs
* [patch](doccano_py/resources/projects/auto_labeling/configs/README.md#patch) - PATCH /v1/projects/{project_id}/auto-labeling/configs/{config_id}
* [update](doccano_py/resources/projects/auto_labeling/configs/README.md#update) - PUT /v1/projects/{project_id}/auto-labeling/configs/{config_id}

### [projects.auto_labeling.label_extractor_testing](doccano_py/resources/projects/auto_labeling/label_extractor_testing/README.md)

* [create](doccano_py/resources/projects/auto_labeling/label_extractor_testing/README.md#create) - POST /v1/projects/{project_id}/auto-labeling/label-extractor-testing

### [projects.auto_labeling.label_mapper_testing](doccano_py/resources/projects/auto_labeling/label_mapper_testing/README.md)

* [create](doccano_py/resources/projects/auto_labeling/label_mapper_testing/README.md#create) - POST /v1/projects/{project_id}/auto-labeling/label-mapper-testing

### [projects.auto_labeling.request_testing](doccano_py/resources/projects/auto_labeling/request_testing/README.md)

* [create](doccano_py/resources/projects/auto_labeling/request_testing/README.md#create) - POST /v1/projects/{project_id}/auto-labeling/request-testing

### [projects.auto_labeling.templates](doccano_py/resources/projects/auto_labeling/templates/README.md)

* [get](doccano_py/resources/projects/auto_labeling/templates/README.md#get) - GET /v1/projects/{project_id}/auto-labeling/templates/{option_name}
* [list](doccano_py/resources/projects/auto_labeling/templates/README.md#list) - GET /v1/projects/{project_id}/auto-labeling/templates

### [projects.catalog](doccano_py/resources/projects/catalog/README.md)

* [list](doccano_py/resources/projects/catalog/README.md#list) - GET /v1/projects/{project_id}/catalog

### [projects.category_type_upload](doccano_py/resources/projects/category_type_upload/README.md)

* [create](doccano_py/resources/projects/category_type_upload/README.md#create) - POST /v1/projects/{project_id}/category-type-upload

### [projects.category_types](doccano_py/resources/projects/category_types/README.md)

* [bulk_delete](doccano_py/resources/projects/category_types/README.md#bulk_delete) - DELETE /v1/projects/{project_id}/category-types
* [create](doccano_py/resources/projects/category_types/README.md#create) - POST /v1/projects/{project_id}/category-types
* [delete](doccano_py/resources/projects/category_types/README.md#delete) - DELETE /v1/projects/{project_id}/category-types/{label_id}
* [get](doccano_py/resources/projects/category_types/README.md#get) - GET /v1/projects/{project_id}/category-types/{label_id}
* [list](doccano_py/resources/projects/category_types/README.md#list) - GET /v1/projects/{project_id}/category-types
* [patch](doccano_py/resources/projects/category_types/README.md#patch) - PATCH /v1/projects/{project_id}/category-types/{label_id}
* [update](doccano_py/resources/projects/category_types/README.md#update) - PUT /v1/projects/{project_id}/category-types/{label_id}

### [projects.comments](doccano_py/resources/projects/comments/README.md)

* [bulk_delete](doccano_py/resources/projects/comments/README.md#bulk_delete) - DELETE /v1/projects/{project_id}/comments
* [create](doccano_py/resources/projects/comments/README.md#create) - POST /v1/projects/{project_id}/comments
* [delete](doccano_py/resources/projects/comments/README.md#delete) - DELETE /v1/projects/{project_id}/comments/{comment_id}
* [get](doccano_py/resources/projects/comments/README.md#get) - GET /v1/projects/{project_id}/comments/{comment_id}
* [list](doccano_py/resources/projects/comments/README.md#list) - GET /v1/projects/{project_id}/comments
* [patch](doccano_py/resources/projects/comments/README.md#patch) - PATCH /v1/projects/{project_id}/comments/{comment_id}
* [update](doccano_py/resources/projects/comments/README.md#update) - PUT /v1/projects/{project_id}/comments/{comment_id}

### [projects.download](doccano_py/resources/projects/download/README.md)

* [create](doccano_py/resources/projects/download/README.md#create) - POST /v1/projects/{project_id}/download
* [list](doccano_py/resources/projects/download/README.md#list) - GET /v1/projects/{project_id}/download

### [projects.download_format](doccano_py/resources/projects/download_format/README.md)

* [list](doccano_py/resources/projects/download_format/README.md#list) - GET /v1/projects/{project_id}/download-format

### [projects.examples](doccano_py/resources/projects/examples/README.md)

* [bulk_delete](doccano_py/resources/projects/examples/README.md#bulk_delete) - DELETE /v1/projects/{project_id}/examples
* [create](doccano_py/resources/projects/examples/README.md#create) - POST /v1/projects/{project_id}/examples
* [delete](doccano_py/resources/projects/examples/README.md#delete) - DELETE /v1/projects/{project_id}/examples/{example_id}
* [get](doccano_py/resources/projects/examples/README.md#get) - GET /v1/projects/{project_id}/examples/{example_id}
* [list](doccano_py/resources/projects/examples/README.md#list) - GET /v1/projects/{project_id}/examples
* [patch](doccano_py/resources/projects/examples/README.md#patch) - PATCH /v1/projects/{project_id}/examples/{example_id}
* [update](doccano_py/resources/projects/examples/README.md#update) - PUT /v1/projects/{project_id}/examples/{example_id}

### [projects.examples.states](doccano_py/resources/projects/examples/states/README.md)

* [create](doccano_py/resources/projects/examples/states/README.md#create) - POST /v1/projects/{project_id}/examples/{example_id}/states
* [list](doccano_py/resources/projects/examples/states/README.md#list) - GET /v1/projects/{project_id}/examples/{example_id}/states

### [projects.members](doccano_py/resources/projects/members/README.md)

* [create](doccano_py/resources/projects/members/README.md#create) - POST /v1/projects/{project_id}/members
* [delete](doccano_py/resources/projects/members/README.md#delete) - DELETE /v1/projects/{project_id}/members
* [get](doccano_py/resources/projects/members/README.md#get) - GET /v1/projects/{project_id}/members/{member_id}
* [list](doccano_py/resources/projects/members/README.md#list) - GET /v1/projects/{project_id}/members
* [patch](doccano_py/resources/projects/members/README.md#patch) - PATCH /v1/projects/{project_id}/members/{member_id}
* [update](doccano_py/resources/projects/members/README.md#update) - PUT /v1/projects/{project_id}/members/{member_id}

### [projects.metrics](doccano_py/resources/projects/metrics/README.md)


### [projects.metrics.category_distribution](doccano_py/resources/projects/metrics/category_distribution/README.md)

* [list](doccano_py/resources/projects/metrics/category_distribution/README.md#list) - GET /v1/projects/{project_id}/metrics/category-distribution

### [projects.metrics.member_progress](doccano_py/resources/projects/metrics/member_progress/README.md)

* [list](doccano_py/resources/projects/metrics/member_progress/README.md#list) - GET /v1/projects/{project_id}/metrics/member-progress

### [projects.metrics.progress](doccano_py/resources/projects/metrics/progress/README.md)

* [list](doccano_py/resources/projects/metrics/progress/README.md#list) - GET /v1/projects/{project_id}/metrics/progress

### [projects.metrics.relation_distribution](doccano_py/resources/projects/metrics/relation_distribution/README.md)

* [list](doccano_py/resources/projects/metrics/relation_distribution/README.md#list) - GET /v1/projects/{project_id}/metrics/relation-distribution

### [projects.metrics.span_distribution](doccano_py/resources/projects/metrics/span_distribution/README.md)

* [list](doccano_py/resources/projects/metrics/span_distribution/README.md#list) - GET /v1/projects/{project_id}/metrics/span-distribution

### [projects.my_role](doccano_py/resources/projects/my_role/README.md)

* [list](doccano_py/resources/projects/my_role/README.md#list) - GET /v1/projects/{project_id}/my-role

### [projects.relation_type_upload](doccano_py/resources/projects/relation_type_upload/README.md)

* [create](doccano_py/resources/projects/relation_type_upload/README.md#create) - POST /v1/projects/{project_id}/relation-type-upload

### [projects.relation_types](doccano_py/resources/projects/relation_types/README.md)

* [bulk_delete](doccano_py/resources/projects/relation_types/README.md#bulk_delete) - DELETE /v1/projects/{project_id}/relation-types
* [create](doccano_py/resources/projects/relation_types/README.md#create) - POST /v1/projects/{project_id}/relation-types
* [delete](doccano_py/resources/projects/relation_types/README.md#delete) - DELETE /v1/projects/{project_id}/relation-types/{label_id}
* [get](doccano_py/resources/projects/relation_types/README.md#get) - GET /v1/projects/{project_id}/relation-types/{label_id}
* [list](doccano_py/resources/projects/relation_types/README.md#list) - GET /v1/projects/{project_id}/relation-types
* [patch](doccano_py/resources/projects/relation_types/README.md#patch) - PATCH /v1/projects/{project_id}/relation-types/{label_id}
* [update](doccano_py/resources/projects/relation_types/README.md#update) - PUT /v1/projects/{project_id}/relation-types/{label_id}

### [projects.span_type_upload](doccano_py/resources/projects/span_type_upload/README.md)

* [create](doccano_py/resources/projects/span_type_upload/README.md#create) - POST /v1/projects/{project_id}/span-type-upload

### [projects.span_types](doccano_py/resources/projects/span_types/README.md)

* [create](doccano_py/resources/projects/span_types/README.md#create) - POST /v1/projects/{project_id}/span-types
* [delete](doccano_py/resources/projects/span_types/README.md#delete) - DELETE /v1/projects/{project_id}/span-types
* [delete_1](doccano_py/resources/projects/span_types/README.md#delete_1) - DELETE /v1/projects/{project_id}/span-types/{label_id}
* [get](doccano_py/resources/projects/span_types/README.md#get) - GET /v1/projects/{project_id}/span-types/{label_id}
* [list](doccano_py/resources/projects/span_types/README.md#list) - GET /v1/projects/{project_id}/span-types
* [patch](doccano_py/resources/projects/span_types/README.md#patch) - PATCH /v1/projects/{project_id}/span-types/{label_id}
* [update](doccano_py/resources/projects/span_types/README.md#update) - PUT /v1/projects/{project_id}/span-types/{label_id}

### [projects.tags](doccano_py/resources/projects/tags/README.md)

* [create](doccano_py/resources/projects/tags/README.md#create) - POST /v1/projects/{project_id}/tags
* [delete](doccano_py/resources/projects/tags/README.md#delete) - DELETE /v1/projects/{project_id}/tags/{tag_id}
* [list](doccano_py/resources/projects/tags/README.md#list) - GET /v1/projects/{project_id}/tags

### [projects.upload](doccano_py/resources/projects/upload/README.md)

* [create](doccano_py/resources/projects/upload/README.md#create) - POST /v1/projects/{project_id}/upload

### [roles](doccano_py/resources/roles/README.md)

* [list](doccano_py/resources/roles/README.md#list) - GET /v1/roles

### [social](doccano_py/resources/social/README.md)


### [social.complete](doccano_py/resources/social/complete/README.md)


### [social.complete.okta_oauth2](doccano_py/resources/social/complete/okta_oauth2/README.md)

* [create](doccano_py/resources/social/complete/okta_oauth2/README.md#create) - POST /social/complete/okta-oauth2/

### [social.links](doccano_py/resources/social/links/README.md)

* [list](doccano_py/resources/social/links/README.md#list) - GET /v1/social/links/

### [tasks](doccano_py/resources/tasks/README.md)


### [tasks.status](doccano_py/resources/tasks/status/README.md)

* [get](doccano_py/resources/tasks/status/README.md#get) - GET /v1/tasks/status/{task_id}

### [users](doccano_py/resources/users/README.md)

* [create](doccano_py/resources/users/README.md#create) - POST /v1/users/create
* [list](doccano_py/resources/users/README.md#list) - GET /v1/users

<!-- MODULE DOCS END -->
