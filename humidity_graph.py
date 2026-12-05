import displayio
from adafruit_display_text import label
from adafruit_display_shapes.line import Line
from adafruit_display_shapes.sparkline import Sparkline
import terminalio

def create_humGraph(splash, bme280, chart_width, chart_height, yStart): 
    humGraph = displayio.Group()
    splash.append(humGraph)

    hum = bme280.humidity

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
    # humSparkline = Sparkline(width = chart_width,
    #                        height = chart_height,
    #                        max_items = 120,
    #                        y_min = 0,
    #                        y_max = 100,
    #                        x = 18,
    #                        y = yStart + 4,
    #                        color = 0xffff00)
    # humGraph.append(humSparkline)

    return humGraph