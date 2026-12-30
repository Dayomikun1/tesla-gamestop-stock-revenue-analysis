"""Build the offline dashboard from the four historical CSV files."""

import pandas as pd
from pathlib import Path
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from plotly.offline import get_plotlyjs

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"


def chart(ticker):
    """Build a pair of vertically aligned price and revenue plots."""
    p = pd.read_csv(DATA / f"{ticker}_price.csv")
    r = pd.read_csv(DATA / f"{ticker}_rev.csv")
    fig = make_subplots(rows=2, cols=1, vertical_spacing=0.19, shared_xaxes=True)
    fig.add_trace(
        go.Scatter(
            x=p.Date.tolist(),
            y=p.Close.round(6).tolist(),
            mode="lines",
            line=dict(color="#2458bb", width=2),
            fill="tozeroy",
            fillcolor="rgba(36,88,187,.065)",
            hovertemplate="%{x|%d %b %Y}<br>Close <b>$%{y:.2f}</b><extra></extra>",
        ),
        row=1,
        col=1,
    )
    fig.add_trace(
        go.Bar(
            x=r.Date.tolist(),
            y=r.Revenue.tolist(),
            width=60 * 86400000,
            marker_color="#108279",
            hovertemplate="%{x|%d %b %Y}<br>Revenue <b>$%{y:,.0f}M</b><extra></extra>",
        ),
        row=2,
        col=1,
    )
    fig.update_layout(
        height=438,
        margin=dict(l=51, r=16, t=33, b=35),
        showlegend=False,
        plot_bgcolor="#ffffff",
        paper_bgcolor="#ffffff",
        font=dict(family="Arial, sans-serif", size=11, color="#51647b"),
        hoverlabel=dict(font_size=14),
        dragmode=False,
    )
    fig.update_xaxes(
        type="date",
        range=["2018-01-01", "2021-07-01"],
        showticklabels=True,
        showgrid=False,
        nticks=6,
        tickformat="%b ’%y",
        fixedrange=True,
        showline=True,
        linecolor="#dfe6ed",
    )
    fig.update_yaxes(
        rangemode="tozero",
        gridcolor="#e0e7ed",
        zeroline=False,
        nticks=5,
        fixedrange=True,
        tickformat=",.0f",
    )
    for y, s, color in [
        (1, "Adjusted close  ·  USD per share", "#2458bb"),
        (0.405, "Quarterly revenue  ·  USD millions", "#087168"),
    ]:
        fig.add_annotation(
            x=0,
            y=y,
            xref="paper",
            yref="paper",
            xanchor="left",
            yanchor="bottom",
            yshift=7,
            text="<b>" + s + "</b>",
            font_size=13,
            font_color=color,
            showarrow=False,
        )
    if ticker == "GME":
        fig.add_shape(
            type="rect",
            xref="x2",
            yref="y2 domain",
            x0="2020-06-01",
            x1="2021-07-01",
            y0=0,
            y1=1,
            line_width=0,
            fillcolor="#f4f1e9",
            layer="below",
        )
    return fig.to_json()


def main():
    template = Path(__file__).with_name("dashboard.html").read_text(encoding="utf-8")
    for ticker in ("TSLA", "GME"):
        template = template.replace(f"__{ticker}__", chart(ticker))
    output = ROOT / "docs" / "index.html"
    output.parent.mkdir(exist_ok=True)
    output.write_text(template.replace("/* PLOTLY_BUNDLE */", get_plotlyjs()), encoding="utf-8")
    print(f"Wrote {output.name}")


if __name__ == "__main__":
    main()
