from utils.loader import load_data
from analyzer import segment_customers

data = load_data("../data/customers.csv")

segment_customers(data)