from dataclasses import dataclass
from datetime import datetime


@dataclass
class HGV:
    plate: str
    rrp: float
    manufacture_date: str
    engine_power: float
    c_drag: float
    cross_section: float

    def __post_init__(self) -> None:
        self.plate = str(self.plate).upper()

        if not self.plate.isalnum():
         raise ValueError("Plate must be alphanumeric")

        if len(self.plate) != 4:
            raise ValueError("HGV plate must be 4 characters long")

        if not 9.0 <= self.cross_section <= 10.0:
            raise ValueError("HGV cross section must be between 9.0 and 10.0")

    @property
    def top_speed(self) -> float:
       """returns the top speed of the HGV in mph"""
       return (2 * self.engine_power/ (1.225 * self.cross_section * self.c_drag)) ** (1 / 3)* 2.23694
    
    def value_on(self, date: datetime) -> float:
        """Return the estimated value in thousands of pounds."""
        manufacture_date = datetime.strptime(self.manufacture_date, "%Y-%m-%d")
        age = date - manufacture_date
        years = age.total_seconds() / (60 * 60 * 24 * 365)
        return self.rrp / (1 + 2 * years**2)   
        

        