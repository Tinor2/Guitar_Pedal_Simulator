
class Pedalchain:
    def __init__(self):
        self.pedals = []
    def add_pedals(self, *pedal:'Pedal'):
        self.pedals.extend(pedal)
    def remove_pedal(self, pedal:'Pedal'):
        self.pedals.remove(pedal)
    
    def link_signal_chain(self):
        for i in range(len(self.pedals) - 1):
            self.pedals[i].change_output(self.pedals[i + 1])
        # Don't set output to None for the last pedal (OUT class doesn't allow it)
        for i in range(1, len(self.pedals)):
            self.pedals[i].change_input(self.pedals[i - 1])
    def __str__(self):
        return " -> ".join([pedal.name for pedal in self.pedals])
    def execute_chain(self):
        for pedal in self.pedals:
            pedal.execute_process()