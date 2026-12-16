from enum import Enum


class ScheduleStatus(str, Enum):
    REGISTERRED = "registered"
    REJECTED = "rejected"
