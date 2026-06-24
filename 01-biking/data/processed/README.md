# Processed data

The first step is to merge the weather and biking data. The script automatically adds some colums as well

uv run ../scripts/merge_data.py --traffic raw/radverkehr-zaehlstellen/100035541/20* --weather raw/weather.csv --output processed/biking_weather_neutor.csv
