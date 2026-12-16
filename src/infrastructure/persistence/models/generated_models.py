# ruff: noqa: E501
from typing import Optional
import datetime

from sqlalchemy import (
    CHAR,
    CheckConstraint,
    DateTime,
    ForeignKeyConstraint,
    Integer,
    PrimaryKeyConstraint,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Users(Base):
    __tablename__ = "users"
    __table_args__ = (PrimaryKeyConstraint("id", name="users_pkey"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    username: Mapped[str] = mapped_column(String(100), nullable=False)
    fullname: Mapped[str] = mapped_column(String(100), nullable=False)
    age: Mapped[int] = mapped_column(Integer, nullable=False)
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(True), nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )
    updated_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(True), nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )
    avatarurl: Mapped[Optional[str]] = mapped_column(Text)

    teacher_schedules: Mapped[list["TeacherSchedules"]] = relationship("TeacherSchedules", back_populates="teacher")


class TeacherSchedules(Base):
    __tablename__ = "teacher_schedules"
    __table_args__ = (
        CheckConstraint(
            "status = 'registered'::bpchar AND reason IS NULL OR status = 'rejected'::bpchar AND reason IS NOT NULL AND length(TRIM(BOTH FROM reason)) > 0",
            name="teacher_schedules_check",
        ),
        ForeignKeyConstraint(["teacher_id"], ["users.id"], name="teacher_schedules_teacher_id_fkey"),
        PrimaryKeyConstraint("id", name="teacher_schedules_pkey"),
        UniqueConstraint("teacher_id", "teaching_date", name="teacher_schedules_teacher_id_teaching_date_key"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    teacher_id: Mapped[int] = mapped_column(Integer, nullable=False)
    teaching_date: Mapped[datetime.datetime] = mapped_column(DateTime(True), nullable=False)
    status: Mapped[str] = mapped_column(CHAR(20), nullable=False, server_default=text("'registered'::bpchar"))
    created_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(True), nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )
    updated_at: Mapped[datetime.datetime] = mapped_column(
        DateTime(True), nullable=False, server_default=text("CURRENT_TIMESTAMP")
    )
    reason: Mapped[Optional[str]] = mapped_column(Text)

    teacher: Mapped["Users"] = relationship("Users", back_populates="teacher_schedules")
