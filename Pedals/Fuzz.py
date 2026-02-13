from .Pedal import Pedal
import math

class Fuzz_Hard(Pedal):
    def __init__(self, volume: float, gain: float):
        super().__init__("Fuzz_Hard", volume)
        self.gain = gain

    def change_gain(self, gain: float):
        self.gain = gain

    def process(self, data: list[float]):
        if self.volume == 0.0:
            return data, self.sample_rate
        output_data = []
        for sample in data:
            # Apply gain and clip
            processed = max(-1.0, min(1.0, sample * self.gain))
            # Apply volume
            processed *= self.volume
            output_data.append(processed)
        return output_data, self.sample_rate

class Fuzz_Soft(Pedal):
    def __init__(self, volume: float, gain: float):
        super().__init__("Fuzz_Soft", volume)
        self.gain = gain

    def change_gain(self, gain: float):
        self.gain = gain

    def process(self, data: list[float] = None):
        if self.volume == 0.0:
            return data, self.sample_rate
        if data is None and self.input:
            data, sample_rate = self.get_input_data()
            self.sample_rate = sample_rate
        
        output_data = [math.tanh(sample * self.gain) * self.volume for sample in data]
        return output_data, self.sample_rate