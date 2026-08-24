from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import uuid


class Department(str, Enum):
    WATER = "Water Supply"
    ELECTRICITY = "Electricity / Power"
    ROADS = "Roads & Infrastructure"
    WASTE = "Waste Management / Sanitation"
    SECURITY = "Security / Safety"
    GENERAL = "General Administration"


class Urgency(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    UNCLASSIFIED = "Unclassified"


@dataclass
class IssueReport:
    """Core OOP entity representing a single citizen issue report."""

    description: str
    department: Department = Department.GENERAL
    urgency: Urgency = Urgency.UNCLASSIFIED
    summary: str = ""
    reference_id: str = field(default_factory=lambda: uuid.uuid4().hex[:8].upper())
    submitted_at: datetime = field(default_factory=datetime.now)

    def to_display_dict(self) -> dict:
        """Encapsulates how this object presents itself to the UI layer."""
        return {
            "Reference ID": self.reference_id,
            "Department": self.department.value,
            "Urgency": self.urgency.value,
            "Summary": self.summary,
            "Submitted": self.submitted_at.strftime("%Y-%m-%d %H:%M"),
        }
