from dataclasses import dataclass
from datetime import datetime
import numpy as np

@dataclass
class Van:
    plate: str
    recommendedRetailPrice: int
    manufactureDate: datetime
    enginePower: int
    vehicleDragCoefficient: int
    crossSection: int

    @property
    def top_speed(self) -> float:
        '''
        Calculate and return top speed in mph
        '''
        air_density = 1.225

        top_speed_ms = np.cbrt((2*self.enginePower)/
                (air_density*self.crossSection*self.vehicleDragCoefficient))
        
        top_speed_mph = top_speed_ms*2.23694

        return top_speed_mph


    def value_on(self, date: datetime) -> float:
        '''
        Calculate the vehicle's estimated value on the given date.
        '''
        current_year = date.year
        manufacturer_year = self.manufactureDate.year
        time_since_assembly = current_year - manufacturer_year

        estimated_value = self.recommendedRetailPrice/(1.6**time_since_assembly)
        return estimated_value