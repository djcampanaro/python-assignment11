import plotly.express as px
import plotly.data as pldata

df = pldata.wind(return_type='pandas')

try:
    df.strength = df['strength'].str.replace(pat={"-": ".", "+": ""}).astype('float')
except KeyError as e:
    print(e)

fig = px.scatter(df, x='frequency', y='strength', color='direction', hover_data='frequency', title='Wind Frequency Vs Strength')
fig.write_html('wind.html', auto_open=True)
