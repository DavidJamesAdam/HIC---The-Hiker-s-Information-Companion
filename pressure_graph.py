import displayio
from adafruit_display_text import label
from adafruit_display_shapes.line import Line
from adafruit_display_shapes.sparkline import Sparkline
import terminalio

def create_presGraph(splash, bme280, chart_width, chart_height, xStart, yStart): 
    presGraph = displayio.Group()
    splash.append(presGraph)

    # Minimum pressure
    pres = bme280.pressure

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
    # presSparkline = Sparkline(width = chart_width,
    #                        height = chart_height,
    #                        max_items = 120,
    #                        y_min = 870,
    #                        y_max = 930,
    #                        x = 19,
    #                        y = 14,
    #                        color = 0x00def0)
    # presGraph.append(presSparkline)

    return presGraph