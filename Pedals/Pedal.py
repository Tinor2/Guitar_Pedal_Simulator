from setup_audio_file import audio_file_to_data, data_to_audio_file

class Pedal:
    def __init__(self, name: str, volume: float):
        self.input = None
        self.output = None
        self.volume = max(0.0, min(1.0, volume))  # Clamp between 0 and 1
        self.sample_rate = None
        self.name = name

        self.output_data = None

    def change_input(self, input: 'Pedal'):
        self.input = input
        print(self.name.capitalize(),' |----> Input changed to', input.name)

    def change_output(self, output: 'Pedal'):
        self.output = output
        print(self.name.capitalize(),' |----> Output changed to', output.name)

    def change_volume(self, volume: float):
        self.volume = max(0.0, min(1.0, volume))
        print(self.name.capitalize(),' |----> Volume changed to', self.volume)

    def get_input_data(self):
        if self.input and self.input.output_data:
            print(self.name.capitalize(),' |----> Input data received')
            return self.input.output_data, self.input.sample_rate
        elif self.input.output_data:
            raise Exception("No input connected to the pedal")
        else:
            raise Exception("No input hasn't prepared the data")

    def process(self, data: list[float] = None):
        return data, self.sample_rate
    def execute_process(self):
        if self.input:
            print(self.name.capitalize(),' |----> Accessing Input Data')
            data, sample_rate = self.get_input_data()
            self.sample_rate = sample_rate
        print(self.name.capitalize(),' |----> Pedal ', self.name, ' processing data')
        data, sample_rate = self.process(data)
        self.output_data = data
        self.sample_rate = sample_rate
        return data, sample_rate
    def send_output_data(self, output_data: list[float]):
        if self.output:
            print(self.name.capitalize(),' |----> Sending Output Data')
            return self.output.process(output_data)
        return output_data, self.sample_rate

class IN(Pedal):
    def __init__(self, name: str, input_file_path: str):
        super().__init__(name, 1.0)
        self.name = 'IN'
        self.output_data, self.sample_rate = audio_file_to_data(input_file_path)
        print(self.name.capitalize(),' |----> Input data loaded')
    def execute_process(self, data: list[float] = None):
        return self.output_data, self.sample_rate

    def load_new_data(self, input_file_path: str):
        self.output_data, self.sample_rate = audio_file_to_data(input_file_path)
        print(self.name.capitalize(),' |----> New Input data loaded')
    def change_input(self, input: 'Pedal'):
        raise Exception("Main Input cannot have an input")

class OUT(Pedal):
    def __init__(self, name: str, output_file_path: str):
        super().__init__(name, 1.0)
        self.name = 'OUT'
        self.output_file_path = output_file_path

    def process(self, data: list[float] = None):
        if data is not None:
            # Get sample rate from input if available
            if self.input:
                self.sample_rate = self.input.sample_rate
            data_to_audio_file(data, self.sample_rate, self.output_file_path)
        return None, None

    def change_output(self, output: 'Pedal'):
        raise Exception("Main Output cannot have an output")
