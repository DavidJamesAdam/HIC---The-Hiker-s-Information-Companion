import board
import displayio
import busio

def general_setup():
    clk_pin, mosi_pin, reset_pin, dc_pin, cs_pin = board.GP18, board.GP19, board.GP16, board.GP20, board.GP17
    
    spi = busio.SPI(clock = clk_pin, MOSI = mosi_pin)

    display_bus = displayio.FourWire(spi, command = dc_pin, chip_select = cs_pin, reset = reset_pin, baudrate=16000000)

    return display_bus

def initialize_display(display):
    splash = displayio.Group()
    display.root_group = splash
    return splash