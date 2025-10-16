import dash
from dash import dcc, html
import dash_bootstrap_components as dbc
import requests
from dash.dependencies import Input, Output

app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = html.Div([
    html.H1("Replay Engine Dashboard"),
    dcc.Graph(id='replay-graph'),
    dcc.Interval(id='interval-component', interval=5000, n_intervals=0)  # Update every 5s
])

@app.callback(Output('replay-graph', 'figure'), Input('interval-component', 'n_intervals'))
def update_graph(n):
    metrics = requests.get('http://localhost:8000/metrics').text
    # Parse metrics simply (for demo; in real, use prometheus parser)
    replays = metrics.count('replay_events_total')  # Placeholder
    errors = metrics.count('replay_errors_total')   # Placeholder
    return {
        'data': [{'x': [1], 'y': [replays], 'type': 'bar', 'name': 'Replays'},
                 {'x': [1], 'y': [errors], 'type': 'bar', 'name': 'Errors'}],
        'layout': {'title': 'Replay Metrics'}
    }

if __name__ == '__main__':
    app.run_server(debug=True, port=8050)