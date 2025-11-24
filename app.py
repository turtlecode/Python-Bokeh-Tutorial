from bokeh.plotting import figure, output_file, show

output_file("example1_line.html")

p = figure(title="Simple Line Plot", x_axis_label="x", y_axis_label="y")
p.line([1, 2, 3, 4], [4, 7, 1, 6], line_width=3)

show(p)


-------------------------------------------------------------------------

from bokeh.plotting import figure, output_file, show

output_file("example2_scatter.html")

p = figure(title="Scatter Plot")
p.scatter([1, 2, 3, 4, 5], [3, 7, 2, 9, 5], size=12)

show(p)

-------------------------------------------------------------------------

from bokeh.plotting import figure, output_file, show

output_file("example3_barchart.html")

x = ["A", "B", "C", "D"]
y = [10, 25, 5, 40]

p = figure(x_range=x, title="Bar Chart")
p.vbar(x=x, top=y, width=0.4)

show(p)


-------------------------------------------------------------------------

from bokeh.plotting import figure, output_file, show
import pandas as pd

output_file("example4_timeseries.html")

dates = pd.date_range("2024-01-01", periods=10)
values = [3, 5, 2, 6, 8, 3, 4, 6, 8, 7]

p = figure(x_axis_type="datetime", title="Time Series Plot")
p.line(dates, values, line_width=2)

show(p)

-------------------------------------------------------------------------

from bokeh.plotting import figure, output_file, show

output_file("example5_hover.html")

p = figure(title="Hover Tool Example", tools="hover")
p.circle([1, 2, 3, 4], [4, 6, 3, 8], size=15)

show(p)

-------------------------------------------------------------------------

from bokeh.plotting import figure, output_file, show

output_file("example6_multiline.html")

p = figure(title="Multiple Line Plot")

p.line([1, 2, 3, 4], [2, 4, 6, 8], line_width=3, legend_label="Line 1")
p.line([1, 2, 3, 4], [8, 6, 4, 2], line_width=3, legend_label="Line 2", line_dash="dashed")

p.legend.location = "top_left"

show(p)

-------------------------------------------------------------------------

from bokeh.layouts import gridplot
from bokeh.plotting import figure, output_file, show

output_file("example7_grid.html")

p1 = figure(title="Plot 1")
p1.line([1, 2, 3], [3, 2, 5])

p2 = figure(title="Plot 2")
p2.vbar(x=[1, 2, 3], top=[4, 7, 1])

grid = gridplot([[p1, p2]])

show(grid)

-------------------------------------------------------------------------

from bokeh.models import ColumnDataSource
from bokeh.plotting import figure, output_file, show

output_file("example8_cds.html")

source = ColumnDataSource(data=dict(
    x=[1, 2, 3, 4, 5],
    y=[3, 7, 8, 5, 2],
    size=[10, 20, 30, 25, 15]
))

p = figure(title="ColumnDataSource Example")
p.circle("x", "y", size="size", source=source)

show(p)

-------------------------------------------------------------------------

from bokeh.io import curdoc
from bokeh.models import Slider
from bokeh.plotting import figure
from bokeh.layouts import column

p = figure(title="Interactive Slider Example")
r = p.line([1,2,3,4], [1,4,9,16], line_width=3)

slider = Slider(start=1, end=5, value=1, step=0.1, title="Multiplier")

def update(attr, old, new):
    factor = slider.value
    r.data_source.data['y'] = [i * factor for i in [1, 4, 9, 16]]

slider.on_change("value", update)

curdoc().add_root(column(slider, p))


-------------------------------------------------------------------------


from bokeh.io import show, output_file
from bokeh.models import GeoJSONDataSource
from bokeh.plotting import figure
import json
import requests

output_file("example10_world_map.html")

# Load world countries GeoJSON
geojson_url = "https://raw.githubusercontent.com/johan/world.geo.json/master/countries.geo.json"
geo = requests.get(geojson_url).json()

source = GeoJSONDataSource(geojson=json.dumps(geo))

p = figure(title="World Map", x_axis_type="mercator", y_axis_type="mercator")
p.patches("xs", "ys", source=source)

show(p)









