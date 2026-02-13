from Pedals import Pedal
from Pedals.Fuzz import Fuzz_Hard, Fuzz_Soft
from Pedals.Pedal import IN, OUT
from Pedalboard import Pedalchain
from Pedals.Volume import Volume
from Pedals.Delay import Delay
from Pedals.Tremelo import Tremelo
# Ensure these directories exist
input_file = "input/arpegio_sample.wav"
output_file = "output/output_arpegio.wav"

# Create pedal chain
input_pedal = IN("IN", input_file)
fuzz = Fuzz_Soft(volume=1, gain=1.0)  # volume 0-1, gain > 1 for distortion
volume = Volume(volume=1)
delay = Delay(volume=0, delay_time=.25)
tremelo = Tremelo(volume=1, frequency=2, phase=0)
output_pedal = OUT("OUT", output_file)
pedal_board = Pedalchain()

pedal_board.add_pedals(input_pedal, delay, volume , output_pedal)
pedal_board.link_signal_chain()

# Connect the pedals
print("\nSIGNAL CHAIN ESTABLISHED")
print(pedal_board)



# Process the audio through the entire chain
pedal_board.execute_chain()