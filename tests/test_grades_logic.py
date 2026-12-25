"""Автотести логіки з пакета app/ (ДЗ 6)."""
from pathlib import Path
import pytest

from app.config import DATA_FILE
from app.data_loader import load_grades, parse_row
from app.exceptions import DataFileError, InvalidRecordError
from app.services import average_by_student, average_by_subject, overall_summary


def test_load_grades_from_homework5_csv():
    records, warnings = load_grades(DATA_FILE)
    assert len(records) == 9
    assert len(warnings) == 3


def test_parse_row_rejects_invalid_grade():
    with pytest.raises(InvalidRecordError):
        parse_row({"student": "Тест", "subject": "Фізика", "grade": "15"})


def test_services_averages_and_summary():
    sample = [
        {"student": "Аня", "subject": "Математика", "grade": 10},
        {"student": "Аня", "subject": "Фізика", "grade": 12},
        {"student": "Богдан", "subject": "Математика", "grade": 8},
    ]
    assert average_by_student(sample) == {"Аня": 11.0, "Богдан": 8.0}
    assert average_by_subject(sample) == {"Математика": 9.0, "Фізика": 12.0}
    summary = overall_summary(sample)
    assert summary["top_student"] == "Аня"


def test_missing_file_raises_data_file_error():
    with pytest.raises(DataFileError):
        load_grades(Path("nonexistent_grades_file.csv"))
