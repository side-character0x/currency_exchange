import requests
from datetime import datetime
import os
import csv

class Exchange_rates:
    def base_query(self):
        base=input("Enter the base currency:").upper()
        return base
    def rates_fetcher(self,base):
        response=requests.get(f"https://api.exchangerate.fun/latest?base={base}")
        if response.status_code!=200:
            print("Server not working!")
            return
        data=response.json()
        return data
    def timestamp_converter(self,timestamp):
        date=datetime.fromtimestamp(timestamp)
        formatted_date = date.strftime("%Y-%m-%d")
        return formatted_date
    def extract_data(self,raw_data):
        timestamp,data=raw_data["timestamp"],raw_data["rates"]
        required_curr=['JPY','NPR','GBP','EUR']
        rates={}
        for curr in required_curr:
            rates[curr]=data[curr]
        return timestamp,rates
    def csv_convert(self,data):
        file_exists=os.path.exists("exchange.csv")
        with open("exchange.csv","a",newline="") as file:
            writer=csv.DictWriter(file,fieldnames=data.keys())
            if not file_exists:
                writer.writeheader()
                writer.writerow(data)
            else:
                writer.writerow(data)
    def display(self,data):
        print(data)
    def main(self):
        base=self.base_query()
        api_data=self.rates_fetcher(base)
        timestamp,rates=self.extract_data(api_data)
        date=self.timestamp_converter(timestamp)
        base_data={'date':date,
                   'base':base}  
        final_data=base_data | rates
        self.csv_convert(final_data)
        self.display(final_data)
        

