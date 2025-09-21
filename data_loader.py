import csv
from datetime import datetime
from models import MarketDataPoint

def load_market_data_from_csv(filename: str):

    datapoints = []

    with open(filename, 'r') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:          
            datapoint = MarketDataPoint(
                timestamp= datetime.fromisoformat(row['timestamp']),
                symbol=row['symbol'],
                price=float(row['price'])
            )
        
            datapoints.append(datapoint)

    return datapoints

