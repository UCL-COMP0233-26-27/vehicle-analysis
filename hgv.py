from dataclasses import dataclass
from datetime import datetime
@dataclass
class HGV:
    """Represent one heavy goods vehicle (HGV) from a row in the input CSV.

    Attributes:
        plate: Four character vehicle registration, stored in uppercase.
        manufacture_date: Date the vehicle was manufactured.
        cross_section: Front facing area of the vehicle in m².
        rrp: Recommended retail price when new, in thousands of pounds.
        engine_power: Engine power in watts.
        c_drag: Drag coefficient, which has no units.
    """

    plate: str
    manufacture_date: datetime
    cross_section: float
    rrp: float
    engine_power: float
    c_drag: float
    
    def __post_init__(self) -> None:
        self.plate = str(self.plate).upper()

        if len(self.plate) != 4 or not self.plate.isalnum():
            raise ValueError("HGV plate must contain exactly four letters or digits.")

        if not 9.0 <= self.cross_section <= 10.0:
            raise ValueError("HGV cross-section must be between 9.0 and 10.0 m².")

    @property
    def top_speed(self) -> float:
        speed_mps = (
            2.0 * self.engine_power / (1.225 * self.c_drag * self.cross_section)
        ) ** (1.0 / 3.0)
        return speed_mps * 2.23694

    def value_on(self, date: datetime) -> float:
        age = date - self.manufacture_date
        age_years = age.total_seconds() / (60 * 60 * 24 * 365)
        return self.rrp / (1.0 + 2.0 * age_years**2)
        
            
