# Raw data

The raw data for this projects comes from two sources: 


## Biking data
The biking data is provided by the city of Münster and can be found on their [open data portal](https://github.com/od-ms/radverkehr-zaehlstellen.git). The data is provided in CSV format and contains information about the number of bikes counted at various locations. 

It can be downloaded using the following command:

```bash
git clone https://github.com/od-ms/radverkehr-zaehlstellen.git
```


## Weather data

The weather data is provided by the [Meteostat API](https://dev.meteostat.net/) and can be downloaded using the `dl_weather_data.py` script located in the `utils` folder. The script allows you to specify a station ID, start date, end date, and output file path for the downloaded data.

You run the script using the following command:

```bash
uv run ../../../utils/dl_weather_data.py --station 10315 --start  2019-01-01  --output weather.csv
```