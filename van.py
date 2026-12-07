from datetime import datetime, timedelta
from pathlib import Path
from string import ascii_uppercase, digits

import numpy as np
import pandas as pd
from dataclasses import dataclass

@dataclass
class Van:
    """
    Represents a van.

    Attributes:
        plate (str): The vehicle's registration plate.
        rrp (float): The recommended retail price.
        engine_power (float): The engine power in watts.
        drag_coefficient (float): The vehicle's drag coefficient.
        cross_section (float): The vehicle's cross-sectional area.
        manufacture_date (str): The vehicle's manufacture date.
    """
    
    plate: str
    rrp: float
    engine_power: float
    drag_coefficient: float
    cross_section: float
    manufacture_date: str

    def __post_init__(self) -> None:
        self.plate = str(self.plate).upper()
        if not all(char.isalnum() for char in self.plate):
            raise ValueError(f"Plate is non-alphanumeric: {self.plate}")
        if len(self.plate) != 7:
            raise ValueError(f"Van Plate is not 7-digits long: {self.plate}")
        x_section = self.cross_section
        if not (2.5 <= x_section <= 4.0):
            raise ValueError(
                f"X-section outside acceptable range (2.5 <= {x_section}! <= 4.0)"
            )
        
        return

    @property
    def top_speed(self) -> float:
        density_of_air = 1.225  # kg m^-3
        MS_TO_MPH = 2.23694
        
        return( 
            MS_TO_MPH * (
            2.0
            * self.engine_power
            / density_of_air
            / self.drag_coefficient
            / self.scross_section
            ) ** (1.0 / 3.0)
        )
    

    def value_on(self, date: datetime) -> float:
        td: timedelta = date - self.manufacture_date
        yrs = td.total_seconds() / (60 * 60 * 24 * 365)
        
        return self.rrp / (1.6**yrs)