# PitchViz 3D

PitchViz 3D is an interactive Streamlit app for exploring MLB pitcher arsenals in three dimensions: velocity, horizontal movement, and induced vertical break.

The app uses Statcast data through `pybaseball` and renders interactive 3D pitch plots with Plotly.

Built by D3 Data Science.

## Features

- Search for MLB pitchers by name
- Select a season and load available Statcast games
- Display games as date plus opponent
- Visualize pitch velocity, horizontal movement, and induced vertical break in 3D
- Dynamically expand the movement scale for unusually large pitch movement

## Run Locally

```powershell
streamlit run app.py
```

## Deploy

Deploy on Streamlit Community Cloud with `app.py` as the main file.
