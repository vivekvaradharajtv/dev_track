# DevTrack

A small issue tracker API built with Django REST Framework. Data is stored in JSON files.

## API tests

### Success

**Create an issue**

![Issue created](screenshots/issue-created.png)

**Create a reporter**

![Reporter created](screenshots/reporter-created.png)

**List all reporters**

![List of reporters](screenshots/reporters-list.png)

**List all issues**

![List of issues](screenshots/issues-list.png)

**Get one issue by id**

![Issue with id 1](screenshots/issue-by-id.png)

**Filter issues by status**

![Issues with status open](screenshots/issues-by-status.png)

### Failure

**Invalid priority**

![Invalid priority rejected](screenshots/issue-invalid-priority.png)

**Issue not found**

![Issue not found](screenshots/issue-not-found.png)

**Duplicate reporter id**

![Duplicate reporter id rejected](screenshots/reporter-duplicate-id.png)
