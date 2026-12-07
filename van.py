from dataclasses import dataclass
from datetime import datetime

@dataclass
class Van:
    plate: str
    manufacture_date: datetime
    cross_section: float

    def __post_init__(self) -> None:
    # Run validation checks or post-input value processing here
        # Plates never use lowercase letters, so convert them to uppercase.
        self.plate = str(self.plate).upper()
        if not self.plate.isalnum():
            raise ValueError(f"Plate is non-alphanumeric: {self.plate}")
        # plate lengths are always 7 digits long
        if len(self.plate) != 7:
            raise ValueError(f"Van Plate is not 7-digits long: {self.plate}")
        # other restrictions: the cross section of the plate is between 2.5 and 4 m^2
        if not (2.5 <= self.cross_section <= 4.0):
            raise ValueError(
                f"X-section outside acceptable range (2.5 <= {self.cross_section}! <= 4.0)"
            )