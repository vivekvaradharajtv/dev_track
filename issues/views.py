from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.exceptions import ParseError

from issues.helpers import find_by_id, load, save, safe_int
from issues.models import Issue, CriticalIssue, LowPriorityIssue, Reporter


def bad_request(message):
    return Response(
        {"error": message},
        status=status.HTTP_400_BAD_REQUEST,
    )


def not_found(message):
    return Response(
        {
            "error": message,
        },
        status=status.HTTP_400_BAD_REQUEST,
    )


@api_view(["GET", "POST"])
def reporters_view(request):
    if request.method == "GET":
        return get_reporters(request)
    return create_reporter(request)


def get_reporters(request):
    reporters = load("reporters.json")
    raw_id = request.query_params.get("id")
    if raw_id is None:
        return Response(reporters)
    reporter_id = safe_int(raw_id)
    if reporter_id is None:
        return bad_request("Id must me a number")
    reporter = find_by_id(reporters, reporter_id)
    if reporter is None:
        return not_found("Reporter not found")
    return Response(reporter)


def create_reporter(request):
    reporters = load("reporters.json")
    try:
        data = request.data
        if not isinstance(data, dict):
            raise ValueError("Body must be json Object")
        reporter = Reporter(data["id"], data["name"], data["email"], data["team"])
        reporter.validate()
        if find_by_id(reporters, reporter.id) is not None:
            raise ValueError("A reporter with same Id already exists.")

    except ParseError:
        return bad_request("Body is not valid json")
    except KeyError as e:
        return bad_request(f"Missing field: {e.args[0]}")
    except ValueError as e:
        return bad_request(str(e))
    reporters.append(reporter.to_dict())
    save("reporters.json", reporters)
    return Response(reporter.to_dict(), status=status.HTTP_201_CREATED)


@api_view(["GET", "POST"])
def issue_view(request):
    if request.method == "GET":
        return get_issues(request)
    return create_issue(request)


def get_issues(request):
    issues = load("issues.json")

    raw_id = request.query_params.get("id")
    wanted_status = request.query_params.get("status")

    if raw_id is not None:
        issue_id = safe_int(raw_id)
        if issue_id is None:
            return bad_request("Id must be a number")
        issue = find_by_id(issues, issue_id)
        if issue is None:
            return not_found("Issue with given id is not found")
        return Response(issue, status=status.HTTP_200_OK)
    if wanted_status is None:
        return Response(issues, status=status.HTTP_200_OK)
    issues = [issue for issue in issues if (issue["status"] == wanted_status)]
    return Response(issues, status=status.HTTP_200_OK)


def build_issue(data):
    if data["priority"] == "crictical":
        issue_class = CriticalIssue
    elif data["priority"] == "low":
        issue_class = LowPriorityIssue
    else:
        issue_class = Issue

    return issue_class(
        data["id"],
        data["title"],
        data["description"],
        data["status"],
        data["priority"],
        data["reporter_id"],
    )


def create_issue(request):
    issues = load("issues.json")
    reporters = load("reporters.json")
    try:
        data = request.data
        if not isinstance(data, dict):
            raise ValueError("Body must be a JSON object")
        issue = build_issue(data)
        issue.validate()
        if find_by_id(issues, issue.id):
            raise ValueError("An issue with this id already exists")
        if find_by_id(reporters, issue.reporter_id) is None:
            raise ValueError("No reporter has this reporter_id")
    except ParseError:
        return bad_request("Body is not valid JSON")
    except KeyError as e:
        return bad_request(f"Missing field: {e.args[0]}")
    except ValueError as e:
        return bad_request(str(e))

    issues.append(issue.to_dict())
    save("issues.json", issues)

    response_data = issue.to_dict()
    response_data["message"] = issue.describe()
    return Response(response_data, status=status.HTTP_201_CREATED)
