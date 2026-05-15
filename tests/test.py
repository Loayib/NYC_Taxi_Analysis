import unittest 
import pandas as pd

class TestCleaningInvariants(unittest.TestCase):
  @classmethod
  def setUpClass(cls):
   cls.df = pd.read_parquet(
   "C:/Users/loayi/OneDrive/Desktop/Workspace/nyc-taxi/data/cleaned/yellow_taxi_2023_H1_clean.parquet",
    engine="fastparquet"
    )
  def  test_fare_amount_positive(self):
    violations = self.df[(self.df["fare_amount"] <= 0) | (self.df["total_amount"] <= 0)]
    self.assertEqual(len(violations), 0)

  def test_tip_tolls_nonnegative(self):
    violations = self.df[(self.df['tip_amount'] < 0 ) | (self.df['tolls_amount']<0)]
    self.assertEqual(len(violations),0)

  def test_mta_tax_valid(self):
     violations = self.df[~ self.df['mta_tax'].isin([0,0.5])]
     self.assertEqual(len(violations),0)
    
  def test_ratecode_invalid(self):
     violations = self.df[(self.df['RatecodeID'] == 99) | (self.df['RatecodeID'].isna())]
     self.assertEqual(len(violations),0)

  def test_payment_type_valid(self):
     violations = self.df[self.df['payment_type'] == 0]
     self.assertEqual(len(violations),0)

  def test_pickup_date(self):
    violations = self.df[(self.df['tpep_pickup_datetime'].dt.year != 2023) | (self.df['tpep_pickup_datetime'].dt.month > 6)]
    self.assertEqual(len(violations),0)
  
  def test_trip_distance_valid(self):
    violations = self.df[(self.df['trip_distance'] <= 0 ) | (self.df['trip_distance'] > 100)]
    self.assertEqual(len(violations),0)

  def test_passenger_count_valid(self):
    violations = self.df[(self.df['passenger_count'] <= 0) | (self.df['passenger_count'] > 6) | (self.df['passenger_count'].isna())]
    self.assertEqual(len(violations),0)

  def test_trip_duration_valid(self):
    violations = self.df[(self.df['trip_duration_minutes'] <0.5) | (self.df['trip_duration_minutes'] > 240)]
    self.assertEqual(len(violations),0)

if __name__ == '__main__':
     unittest.main()