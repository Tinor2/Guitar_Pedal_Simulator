from .Pedal import Pedal

class Volume(Pedal):
    def __init__(self, volume: float):
        super().__init__("Volume", volume)
        self.volume = volume
    def change_volume(self, volume: float):
        self.volume = volume
    def process(self, data: list[float] = None):
        if self.volume == 0.0:
            return data, self.sample_rate
        if data is None and self.input:
            data, sample_rate = self.get_input_data()
            self.sample_rate = sample_rate
        output_data = []
        for i in range(len(data)):
            output_data.append(data[i] * self.volume)
        return output_data, self.sample_rate