# Marimo interactive notebook: analysis.py
# Contact: 23f2001336@ds.study.iitm.ac.in

import marimo as mo

app = mo.App()


@app.cell
def __():
    """
    Imports and global configuration.

    Data flow:
    - Provides `np`, `pd`, and `px` for later cells.
    """
    import numpy as np
    import pandas as pd
    import plotly.express as px

    return np, pd, px


@app.cell
def __(mo=mo):
    """
    Widget definition cell.

    Data flow:
    - Defines `corr_slider`, which controls the correlation strength
      between X and Y in the synthetic dataset.
    - Used by downstream cells to regenerate data and plots interactively.
    """
    corr_slider = mo.ui.slider(
        start=0,
        stop=100,
        step=5,
        value=50,
        label="Correlation strength (%)",
    )

    # Display the widget
    corr_slider

    return corr_slider


@app.cell
def __(np, pd, corr_slider):
    """
    Synthetic data generation based on slider.

    Data flow:
    - Depends on `np`, `pd` (from the imports cell)
      and `corr_slider` (from the widget cell).
    - Produces:
        - `df`: a DataFrame with columns ['x', 'y']
        - `corr_strength`: numeric value in [0, 1] representing correlation.
    """
    # Convert slider value (0–100) to correlation strength 0.0–1.0
    corr_strength = corr_slider.value / 100.0

    # Base X variable
    n = 300
    x = np.linspace(0, 10, n)

    # Noise level decreases as correlation strength increases
    noise_scale = 1.5 * (1.0 - corr_strength)

    # Create Y as a function of X plus noise
    y = 2.0 * x + np.random.normal(0, noise_scale, size=n)

    df = pd.DataFrame({"x": x, "y": y})

    df, corr_strength

    return corr_strength, df


@app.cell
def __(df, px, corr_strength):
    """
    Visualization cell: scatter plot.

    Data flow:
    - Depends on `df` and `corr_strength` from the data generation cell,
      and `px` from the imports cell.
    - Produces an interactive scatter plot that updates whenever the
      slider value changes.
    """
    title = f"X vs Y (approx. correlation strength: {corr_strength:.2f})"
    fig = px.scatter(df, x="x", y="y", title=title, trendline="ols")
    fig


@app.cell
def __(mo=mo, corr_strength=corr_strength):
    """
    Dynamic markdown explanation based on current widget state.

    Data flow:
    - Depends on `corr_strength` from the data generation cell.
    - Produces Markdown output that updates whenever the slider changes.
    """
    # Qualitative description based on strength
    if corr_strength > 0.8:
        description = "a **strong positive** linear relationship"
    elif corr_strength > 0.5:
        description = "a **moderate** positive relationship"
    elif corr_strength > 0.2:
        description = "a **weak** positive relationship"
    else:
        description = "almost **no clear** linear relationship"

    md = mo.md(
        f"""
### Relationship Summary

- Current slider value: **{corr_strength * 100:.0f}%**
- This corresponds to {description} between `x` and `y`.

As you move the slider, the noise in the data changes:

- Higher values → less noise → points lie closer to the regression line  
- Lower values → more noise → points are more scattered
        """
    )

    md


@app.cell
def __(mo=mo):
    """
    Top-level notebook description.

    This cell is purely documentation and does not feed other cells directly,
    but it explains how the notebook is structured and how data flows.
    """
    mo.md(
        """
# Interactive Data Analysis Notebook

This Marimo notebook demonstrates:

- Variable dependencies between cells
- An interactive slider widget
- Dynamic markdown that responds to the widget state
- Clear comments explaining **data flow** between cells

Use the slider to change the correlation strength between variables `x` and `y`
and observe how the scatter plot and analysis text update.
        """
    )


if __name__ == "__main__":
    app.run()
