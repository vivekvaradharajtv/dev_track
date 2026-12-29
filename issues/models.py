from django.db import models

# Create your models here.
from abc import ABC, abstractmethod
import re
from typing import override

EmailRegex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"


class BaseEntity(ABC):
    @abstractmethod
    def validate(self):
        pass

    @abstractmethod
    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
            if not key.startswith("_")
            # This is to exclude any private attributes
            # (those starting with an underscore) from the dictionary
            # representation of the object. It ensures that only
            # public attributes are included in the output of the to_dict method.
        }


class Reporter(BaseEntity):
    def __init__(self, id, name, email, team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team

    def validate(self):
        if not self.name or not self.email or not self.team:
            raise ValueError("Missing required fields.")
        if not isinstance(self.name, str):
            raise ValueError("Invalid data types for name.")
        if not isinstance(self.email, str) or not re.match(EmailRegex, self.email):
            raise ValueError("Invalid data types for email.")
        if not isinstance(self.team, str):
            raise ValueError("Invalid data types for team.")

    def to_dict(self):
        return super().to_dict()


class Issue(BaseEntity):

    ALLOWED_STATUSES = ["open", "in_progress", "resolved", "closed"]

    ALLOWED_PRIORITIES = ["low", "medium", "high", "critical"]

    def __init__(
        self, id: int, title: str, description: str, status, priority, reporter_id: int
    ):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id

    @override
    def validate(self):
        if not isinstance(self.id, int):
            raise ValueError("Id must be a number")
        if not self.title:
            raise ValueError("Title cannot be empty")
        if self.status not in self.ALLOWED_STATUSES:
            raise ValueError(
                "Stauts must be one of these open, in_progress, resolved, closed"
            )
        if self.priority not in self.ALLOWED_PRIORITIES:
            raise ValueError(
                "Priority must be one of these low, medium, high, crictical"
            )

    def describe(self):
        return f"{self.title} [{self.priority}]"

    def to_dict(self):
        return super().to_dict()


class CriticalIssue(Issue):
    @override
    def describe(self):
        return f"[URGENT] {self.title} — needs immediate attention"


class LowPriorityIssue(Issue):
    @override
    def describe(self):
        return f"{self.title} — low priority, handle when free"
