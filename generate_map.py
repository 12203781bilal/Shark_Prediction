import pandas as pd
import plotly.express as px
import json

# Load the shark data
print("Loading shark data...")
shark_df = pd.read_csv('data/1754633975.csv', skiprows=14)

print(f"Data shape: {shark_df.shape}")
print(f"Columns: {shark_df.columns.tolist()}")
print(f"First few rows:")
print(shark_df.head())

# Create the scatter_geo plot exactly as requested
fig = px.scatter_geo(shark_df,
                     lat='Center Lat',
                     lon='Center Long',
                     color='Overall Probability',
                     hover_name='C-Square Code',
                     projection='natural earth',
                     title='Global Distribution of Great White Sharks',
                     color_continuous_scale='Viridis',
                     size_max=8,
                     opacity=0.7)

# Update layout for better appearance
fig.update_layout(
    height=window.innerHeight - 80,
    geo=dict(
        showland=True,
        landcolor='rgb(240, 240, 240)',
        coastcolor='rgb(100, 100, 100)',
        showocean=True,
        oceancolor='rgb(200, 220, 240)',
        showcountries=True,
        countrycolor='rgb(180, 180, 180)',
    ),
    hovermode='closest'
)

# Save as HTML
html_content = fig.to_html(include_plotlyjs=False)
print("\nMap HTML generated successfully!")
print(f"HTML size: {len(html_content)} bytes")

# Save to file for inspection
with open('map_plotly.html', 'w') as f:
    f.write(html_content)

print("Saved to map_plotly.html")

# Also show it
fig.show()
