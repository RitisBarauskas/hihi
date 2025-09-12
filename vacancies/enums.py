from enum import Enum


class ApplicationStatusEnum(Enum):
    PENDING = "pending"
    REVIEWED = "reviewed"
    INTERVIEW_SCHEDULED = "interview_scheduled"
    REJECTED = "rejected"
