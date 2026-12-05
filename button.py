import board
import digitalio

def initialize_button():
    button = digitalio.DigitalInOut(board.GP22)
    button.switch_to_input(pull=digitalio.Pull.UP)
    return button