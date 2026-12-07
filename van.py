from datetime import datetime, timedelta
from pathlib import Path
from string import ascii_uppercase, digits

import numpy as np
import pandas as pd

class Van:
    def __init__(self, plate, rrp, engine_power,
                 drag_coefficient, cross_section, manufacture_date):
        self.plate = plate
        self.rrp = rrp
        self.engine_power = engine_power
        self.drag_coefficient = drag_coefficient
        self.cross_section = cross_section
        self.manufacture_date = manufacture_date
        