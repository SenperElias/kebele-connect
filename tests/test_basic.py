import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from models import IssueReport, Department, Urgency
from ai_service import IssueClassifierService


def test_issue_report_defaults():
    report = IssueReport(description="Test issue")
    assert report.department == Department.GENERAL
    assert report.urgency == Urgency.UNCLASSIFIED
    assert len(report.reference_id) == 8


def test_to_display_dict_has_expected_keys():
    report = IssueReport(description="Test issue")
    d = report.to_display_dict()
    assert set(d.keys()) == {
        "Reference ID", "Department", "Urgency", "Summary", "Submitted"
    }


def test_validate_accepts_well_formed_ai_output():
    svc = IssueClassifierService.__new__(IssueClassifierService)  # skip __init__ (no API key needed)
    result = svc._validate({
        "department": "Water Supply",
        "urgency": "High",
        "summary": "No water for three days on Bole street."
    })
    assert result["department"] == "Water Supply"
    assert result["urgency"] == "High"


def test_validate_falls_back_on_bad_department():
    svc = IssueClassifierService.__new__(IssueClassifierService)
    result = svc._validate({
        "department": "Not A Real Department",
        "urgency": "High",
        "summary": "Something"
    })
    assert result["department"] == Department.GENERAL.value
    assert result["urgency"] == Urgency.UNCLASSIFIED.value


def test_validate_falls_back_on_missing_summary():
    svc = IssueClassifierService.__new__(IssueClassifierService)
    result = svc._validate({
        "department": "Water Supply",
        "urgency": "High",
        "summary": ""
    })
    assert result["department"] == Department.GENERAL.value
