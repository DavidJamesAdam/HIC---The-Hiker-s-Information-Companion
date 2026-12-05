import time
import terminalio
import displayio
from adafruit_display_text import label
from adafruit_ssd1351 import SSD1351
from adafruit_display_shapes.sparkline import Sparkline
from adafruit_display_shapes.line import Line

from sensors import initialize_sensors, configure_sensor
from button import initialize_button
from display_setup import initialize_display, general_setup
from info_tab import create_infoTab
from temperature_graph import create_tempGraph
from humidity_graph import create_humGraph
from pressure_graph import create_presGraph
from altitude_graph import create_altGraph
# |--- We are setting up our GPIO pins and digital logic here ---|

# Initialize sensors
bme280, sensor = initialize_sensors()
configure_sensor(sensor, bme280)

# Initialize button
button = initialize_button()

# Used for cycling through graphs when button pushed
i = 1

# | Setting up the OLED with displayio |
# Release any resources currently in use for the displays
displayio.release_displays()

# Setting up dispaly and pins to Pico GPIO pins
display_bus = general_setup()
display = SSD1351(display_bus, width=128, height=128)

# This is our root group
splash = initialize_display(display)

# Graph size for all graphs
chart_width = 108
chart_height = 120

# Start position for all graphs
xStart = 27
yStart = 8

# |--- Creating canvas and graphs ---|

infoTab, temperature, pressure, altitude, humidity, battery = create_infoTab(splash, bme280, sensor)
tempGraph = create_tempGraph(splash, bme280, chart_width, chart_height, xStart, yStart)
# humGraph = create_humGraph(splash, bme280, chart_width, chart_height, yStart)
# presGraph = create_presGraph(splash, bme280, chart_width, chart_height, xStart, yStart)
# altGraph = create_altGraph(splash, bme280, chart_width, chart_height, xStart, yStart)

# Our four different graph subgroups
# infoTab = displayio.Group() # Info tab
# tempGraph = displayio.Group() # Temperature
humGraph = displayio.Group() # Humidity
presGraph = displayio.Group() # Atmospheric Pressure
altGraph = displayio.Group() # Altitude

# Adding graph subgroups to root group
# splash.append(infoTab)
# splash.append(tempGraph)
splash.append(humGraph)
splash.append(presGraph)
splash.append(altGraph)

# # Dynamic graph line that displays data
tempSparkline = Sparkline(width = chart_width,
                       height = chart_height,
                       max_items = 120,
                       y_min = bme280.temperature - 2,
                       y_max = bme280.temperature + 3,
                       x = xStart + 1,
                       y = yStart,
                       color = 0x08ff08)
tempGraph.append(tempSparkline)

# | Humidity graph |

# Minumum humidity
hum = 0
# hum = bme280.humidity

# Title
humTitle = label.Label(terminalio.FONT,
                          text = "Humidity %",
                          color = 0xffffff,
                          anchor_point = (1, 0.5),
                          anchored_position = (128, 5)
                          )
humGraph.append(humTitle)

# Horizontal lines and y axis labels
for x in range(123, yStart, -int(110/10)):
    maxHum_area = label.Label(terminalio.FONT,
                          text = str(hum),
                          color = 0xffffff,
                          anchor_point = (0, 0.5),
                          anchored_position = (0, x)
                          )
    humGraph.append(maxHum_area)
    humGraph.append(Line(18, x, 126, x, 0x0000b9))
    hum += 10
    
# Vertical lines to complete the graph
for x in range(18, 128, 12):
    humGraph.append(Line(x, 13, x, 123, 0x0000b9))

# Dynamic graph line that displays data
humSparkline = Sparkline(width = chart_width,
                       height = chart_height,
                       max_items = 120,
                       y_min = 0,
                       y_max = 100,
                       x = 18,
                       y = yStart + 4,
                       color = 0xffff00)
humGraph.append(humSparkline)

# | Atmospheric Pressure Graph |

# Minimum pressure
pres = 870

# Title
presTitle = label.Label(terminalio.FONT,
                          text = "Pressure (hPa)",
                          color = 0xffffff,
                          anchor_point = (1, 0.5),
                          anchored_position = (128, 5)
                          )
presGraph.append(presTitle)

# Horizontal lines and y axis labels
for x in range(123, 8, -int(160/10)):
    maxPres_area = label.Label(terminalio.FONT,
                          text = str(pres),
                          color = 0xffffff,
                          anchor_point = (0, 0.5),
                          anchored_position = (0, x)
                          )
    presGraph.append(maxPres_area)
    presGraph.append(Line(18, x, 126, x, 0xca0000))
    pres += 10
    
# Vertical lines to complete the graph
for x in range(18, 128, int(120/10)):
    presGraph.append(Line(x, 11, x, 123, 0xca0000))

# Dynamic graph line that displays data
presSparkline = Sparkline(width = chart_width,
                       height = chart_height,
                       max_items = 120,
                       y_min = 870,
                       y_max = 930,
                       x = 19,
                       y = 14,
                       color = 0x00def0)
presGraph.append(presSparkline)


# | Altitude graph |

# Minimum altitude
alt = 5

# Title
altTitle = label.Label(terminalio.FONT,
                          text = "Altitude (mtr x100)",
                          color = 0xffffff,
                          anchor_point = (1, 0.5),
                          anchored_position = (128, 5)
                          )
altGraph.append(altTitle)

# Horizontal lines and y axis labels
for x in range(123, 8, -int(150/10)):
    maxAlt_area = label.Label(terminalio.FONT,
                          text = str(alt),
                          color = 0xffffff,
                          anchor_point = (0, 0.5),
                          anchored_position = (0, x)
                          )
    altGraph.append(maxAlt_area)
    altGraph.append(Line(18, x, 126, x, 0x006622))
    alt += 1
    
# Vertical lines to complete the graph
for x in range(18, 128, int(120/10)):
    altGraph.append(Line(x, 18, x, 123, 0x006622))

# Dynamic graph line that displays data
altSparkline = Sparkline(width = chart_width,
                       height = chart_height,
                       max_items = 120,
                       y_min = 500,
                       y_max = 1200,
                       x = 19,
                       y = 14,
                       color = 0xff0000)
altGraph.append(altSparkline)

# Set visibility of target object inside of layer
def layerVisibility(state, layer, target):
    try:
        if state == "show":
            time.sleep(0.1)
            layer.append(target)
        elif state == "hide":
            layer.remove(target)
    except ValueError:
        pass
    
layerVisibility("show", splash, tempGraph)
layerVisibility("hide", splash, humGraph)
layerVisibility("hide", splash, presGraph)
layerVisibility("hide", splash, altGraph)
layerVisibility("hide", splash, infoTab)

def switch_view(what_view):
    if what_view == 1:
        layerVisibility("hide", splash, humGraph)
        layerVisibility("hide", splash, presGraph)
        layerVisibility("hide", splash, altGraph)
        layerVisibility("show", splash, tempGraph)
        layerVisibility("hide", splash, infoTab)
    elif what_view == 2:
        layerVisibility("show", splash, humGraph)
        layerVisibility("hide", splash, presGraph)
        layerVisibility("hide", splash, altGraph)
        layerVisibility("hide", splash, tempGraph)
        layerVisibility("hide", splash, infoTab)
    elif what_view == 3:
        layerVisibility("hide", splash, humGraph)
        layerVisibility("show", splash, presGraph)
        layerVisibility("hide", splash, altGraph)
        layerVisibility("hide", splash, tempGraph)
        layerVisibility("hide", splash, infoTab)
    elif what_view == 4:
        layerVisibility("hide", splash, humGraph)
        layerVisibility("hide", splash, presGraph)
        layerVisibility("show", splash, altGraph)
        layerVisibility("hide", splash, tempGraph)
        layerVisibility("hide", splash, infoTab)       
    elif what_view == 5:
        layerVisibility("hide", splash, humGraph)
        layerVisibility("hide", splash, presGraph)
        layerVisibility("hide", splash, altGraph)
        layerVisibility("hide", splash, tempGraph)
        layerVisibility("show", splash, infoTab)

while True:

    if button.value == False:
        if i == 1:
            switch_view(2)
            i = 2
        elif i == 2:
            switch_view(3)
            i = 3
        elif i == 3:
            switch_view(4)
            i = 4
        elif i == 4:
            switch_view(5)
            i = 5
        elif i == 5:
            switch_view(1)
            i = 1
    if i == 1:
        print("\nTemperature: %0.1f C" % bme280.temperature)
        #if bme280.temperature > tempGraph.y:
    elif i == 2:
        print("Humidity: %0.1f %%" % bme280.relative_humidity)
    elif i == 3:
        print("Pressure: %0.1f hPa" % bme280.pressure)
    elif i == 4:
        print("Altitude: %0.2f meters" % bme280.altitude)
    elif i == 5:
        temperature.text = str("%.2f"%(bme280.temperature)) + " C"
        humidity.text = str("%.2f"%(bme280.relative_humidity)) + " %"
        pressure.text = str("%.2f"%(bme280.pressure)) + " hPa"
        altitude.text = str("%.2f"%(bme280.altitude)) + " m"
        
    display.auto_refresh = False
    tempSparkline.add_value(bme280.temperature)
    humSparkline.add_value(bme280.relative_humidity)
    presSparkline.add_value(bme280.pressure)
    altSparkline.add_value(bme280.altitude)
    display.auto_refresh = True
    
    try:
        print(
            "Battery: %0.3f Volts / %0.1f %%"
            % (sensor.cell_voltage, sensor.cell_percent)
        )
    except OSError:
        print("retry reads")
    
    time.sleep(0.1)
