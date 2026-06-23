#!/usr/bin/env python3

from datetime import date, datetime, timedelta
import argparse
import matplotlib.pyplot as plt
import meteostat as ms


def valid_date(date_str):
    """Validate and parse date string in YYYY-MM-DD format."""
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except ValueError:
        raise argparse.ArgumentTypeError(
            f"Invalid date format: '{date_str}'. Expected format: YYYY-MM-DD"
        )

yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

# Parse command line arguments
parser = argparse.ArgumentParser(description="Download weather data")

#start date
parser.add_argument(
    "--start",
    type=valid_date,        # Validates format automatically
    required=True,
    help="Start date in YYYY-MM-DD format"
)

parser.add_argument(
    "--end",
    type=valid_date,        # Validates format automatically
    required=False,         # Not required since it has a default
    default=yesterday,      # Default is yesterday
    help=f"End date in YYYY-MM-DD format (default: yesterday = {yesterday})"
)

parser.add_argument(
    "--output",
    type=str,
    required=True,
    help="Output CSV file path (default: data/weather_data.csv)"
)


parser.add_argument(
    "--station",
    type=str,
    required=True,
    help="Station ID to use for data retrieval"
)
args = parser.parse_args()



if args.start > args.end:
    parser.error(f"Start date ({args.start}) must be before end date ({args.end})")


# Specify location and time range

# Get daily data & perform interpolation
ts = ms.hourly(ms.Station(id=args.station), args.start, args.end)
df = ts.fetch()

df.to_csv(args.output, index=True)
