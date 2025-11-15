import panel as pn

pn.extension()
import param
import pandas as pd

import hvplot.pandas
import holoviews as hv

hv.extension("bokeh")

def get_data():
    return pd.DataFrame.from_dict({
        "A": range(10),
        "B": range(10, 20)
    })


class App(param.Parameterized):
    show_curve_A = param.Boolean(default=True, doc="True/False show/hide curve A")

    data_frame = param.DataFrame(get_data())

    colors = {"A": "blue", "B": "red"}

    def get_plot(self):
        
        y_list = ["B"]
        if self.show_curve_A:
            y_list = ["A"] + y_list


        fig = None

        for y in y_list:
            p = self.data_frame.hvplot.line(y=y, label=y, color=self.colors[y], responsive=True, legend=True)
            if fig is None:
                fig = p
            else:
                fig = fig * p * p

        return fig.opts(title="test", 
                        ylabel="ylabel", 
                        show_legend=True)

def main():

    app = App()

    pn.Column(
        pn.Row(pn.Param(app.param["show_curve_A"])),
        pn.Row(app.get_plot)
    ).servable()


if __name__.startswith("bokeh"):
    main()
