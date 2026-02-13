from .Pedal import Pedal

class Delay(Pedal):
    def __init__(self, volume: float, delay_time: float):
        super().__init__("Delay", volume)
        self.delay_time = delay_time
    def process(self, data: list[float] = None):
        output_data = [0.0] * len(data)
        delay = data.copy()
        for i in range(len(data)): delay[i] = data[i] * self.volume
        buffer = [0.0] * int(self.delay_time * self.sample_rate)
        delay = buffer + delay
        for i in range(len(data)):
            output_data[i] = delay[i] + data[i]
        return output_data, self.sample_rate

