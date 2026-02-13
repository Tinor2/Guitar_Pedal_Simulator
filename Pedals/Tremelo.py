from .Pedal import Pedal
from math import sin

class Tremelo(Pedal):
    def __init__(self, volume: float, frequency: float, phase: float):
        super().__init__("Tremelo", volume)
        self.frequency = frequency
        self.phase = phase
    def process(self, data: list[float] = None) :
        if self.volume == 0.0:
            return data, self.sample_rate
        output_data = [0.0] * len(data)
        for i in range(len(data)):
            tremelo_sample = max(0.0, min(1.0,(self.volume * sin(i*self.sample_rate*self.frequency + self.phase))))
            output_data[i] = data[i] * tremelo_sample
        return output_data, self.sample_rate

        