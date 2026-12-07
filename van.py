from dataclasses import dataclass
from datetime import datetime

density_of_air = 1.225  # kg m^-3
MS_TO_MPH  = 2.23694 # convert to mph


@dataclass
class Van:
    plate: str
    manufacture_date: datetime
    cross_section: float
    rrp: float
    engine_power: float
    drag_coefficient: float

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


    @property
    def top_speed(self) -> float:
        
    # Calculate and return top speed in mph
    # top speed = cube root of (2P / (ρ × A × C_drag))
        speed = MS_TO_MPH * (
        2.0
        * self.engine_power #In the class, the values are stored as attributes on self
        / density_of_air
        / self.drag_coefficient
        / self.cross_section
    ) ** (1.0 / 3.0)
        
        return speed
    
    
    def value_on(self, date: datetime) -> float:
        t = datetime.now()  # using today as an example, but could be any date
        td = t - self.manufacture_date
        yrs = td.total_seconds() / (60 * 60 * 24 * 365)
        # V = RRP / 1.6^t
        p = self.rrp / (1.6**yrs)