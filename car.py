from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Mapping


@dataclass
class Car:
    """A car's specifications as supplied by the manufacturer.

    The plate is the vehicle registration. ``rrp`` is the new retail price in
    thousands of pounds, and ``manufacture_date`` is the assembly completion
    date. ``engine_power`` is in watts, ``drag_coefficient`` is dimensionless,
    and ``cross_section`` is the frontal area in square metres.
    """

    plate: str
    rrp: float
    manufacture_date: datetime
    engine_power: float
    drag_coefficient: float
    cross_section: float

    def __post_init__(self) -> None:
        self.plate = self.plate.upper()
        if len(self.plate) != 7 or not self.plate.isalnum():
            raise ValueError(
                f"Car plate must contain 7 alphanumeric characters: {self.plate!r}"
            )
        if not 2.0 <= self.cross_section <= 2.4:
            raise ValueError(
                f"Car cross section must be between 2.0 and 2.4 m²: {self.cross_section}"
            )

    @classmethod
    def from_csv_row(cls, row: Mapping[str, str]) -> Car:
        """Create a car from one row returned by csv.DictReader."""
        drag_column = "Drag Coefficient" if "Drag Coefficient" in row else "c_drag"
        return cls(
            plate=row["Plate"],
            rrp=float(row["RRP"]),
            manufacture_date=datetime.strptime(row["Manufacture Date"], "%Y-%m-%d"),
            engine_power=float(row["Engine Power"]),
            drag_coefficient=float(row[drag_column]),
            cross_section=float(row["Cross Section"]),
        )

    @property
    def top_speed(self) -> float:
        """Return the theoretical top speed in miles per hour."""
        air_density = 1.225
        speed_mps = (
            2 * self.engine_power
            / (air_density * self.cross_section * self.drag_coefficient)
        ) ** (1 / 3)
        return 2.23694 * speed_mps

    def value_on(self, date: datetime) -> float:
        """Return the estimated value on the given date in thousands of pounds."""
        years = (date - self.manufacture_date) / timedelta(days=365)
        return self.rrp / 2**years
