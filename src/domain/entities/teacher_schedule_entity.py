from dataclasses import dataclass
from datetime import datetime

from src.domain.enums.schedule_status import ScheduleStatus


@dataclass
class TeacherScheduleEntity:
    id: int
    teacher_id: int
    teaching_date: datetime
    status: ScheduleStatus = ScheduleStatus.REGISTERRED
    reason: str | None = None
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

    def __post_init__(self):
        if self.status == ScheduleStatus.REGISTERRED:
            if self.reason is not None:
                raise ValueError("Đã đăng ký buổi dạy thì không cần ghi lý do")
        elif self.status == ScheduleStatus.REJECTED:
            if self.reason is None:
                raise ValueError("Phải có lý do khi hủy buổi dạy")
