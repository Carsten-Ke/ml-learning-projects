#!/usr/bin/env python3

import argparse
import pandas as pd

def main():
    # 1. Setup argparse
    parser = argparse.ArgumentParser(description="Merge multiple traffic data files with hourly weather data.")
    
    parser.add_argument('--traffic', nargs='+', required=True, 
                        help="One or more paths to traffic CSV files")
    parser.add_argument('--weather', required=True, 
                        help="Path to the weather CSV file")
    parser.add_argument('--output', default='merged_traffic_weather_hourly.csv', 
                        help="Output filename (default: merged_traffic_weather_hourly.csv)")

    args = parser.parse_args()

    # 2. Load and combine all traffic files
    traffic_list = []
    for file in args.traffic:
        print(f"Loading traffic file: {file}")
        df_temp = pd.read_csv(file)
        traffic_list.append(df_temp)
    
    df_traffic = pd.concat(traffic_list, ignore_index=True)

    # Only keep the first two columns (Datetime and total traffic)
    df_traffic = df_traffic.iloc[:, [0, 1]]
    df_traffic.columns = ['Datetime', 'total_traffic']

    # 3. Load weather data
    print(f"Loading weather file: {args.weather}")
    df_weather = pd.read_csv(args.weather)

    # 4. Process Time (The "Mixed Timezone" Fix)
    
    # Traffic: Keep as naive (no timezone)
    df_traffic['Datetime'] = pd.to_datetime(df_traffic['Datetime'])
    
    # Weather: 
    # 1. utc=True handles the mixed +01:00 and +02:00 offsets by converting all to UTC.
    # 2. .dt.tz_convert('Europe/Berlin') moves them from UTC back to Berlin local time.
    # 3. .dt.tz_localize(None) removes the label so it matches the naive bike data.
    df_weather['time'] = (
        pd.to_datetime(df_weather['time'], utc=True)
        .dt.tz_convert('Europe/Berlin')
        .dt.tz_localize(None)
    )

    # 5. Aggregate the traffic data to HOURLY
    df_traffic = df_traffic.set_index('Datetime')
    df_traffic_hourly = df_traffic.resample('h').sum()

    # Move index back to column and rename to match weather file's 'time' column
    df_traffic_hourly = df_traffic_hourly.reset_index()
    df_traffic_hourly.rename(columns={'Datetime': 'time'}, inplace=True)

    # 6. Merge the two dataframes
    merged_df = pd.merge(df_traffic_hourly, df_weather, on='time', how='inner')


    ## 7. Feature Engineering
    #merged_df['time'] = pd.to_datetime(df['time'])
    #merged_df = merged_df.drop('station', axis=1)

    # Extract features
    merged_df['hour'] = merged_df['time'].dt.hour
    merged_df['day_of_week'] = merged_df['time'].dt.dayofweek
    merged_df['month'] = merged_df['time'].dt.month
    merged_df['is_weekend'] = merged_df['time'].dt.dayofweek >= 5


    # Display result and save
    print("\nMerge complete. Preview of result:")
    if not merged_df.empty:
        print(merged_df.head())
    else:
        print("Warning: No matching timestamps found between traffic and weather data.")
    
    merged_df.to_csv(args.output, index=False)
    print(f"\nSuccessfully saved to {args.output}")

if __name__ == "__main__":
    main()