#notebook/churn_analysis.py

#import bibliotecas
import pandas as pd
import numpy as np
import os
import matplotlib.pyplot as plt
import seaborn as sns

#configuracao de plot
sns.set(style="whitegrid")

#caminho base
DATA_PATH = '../data/churn/raw'

#load CSVs
orders = pd.read_csv(DATA_PATH + 'olist_orders_dataset.csv')
customers = pd.read_csv (DATA_PATH + 'olist_customers_dataset.csv')
order_item = pd.read_csv (DATA_PATH +'olist_order_items_dataset.csv')
products = pd.read_csv (DATA_PATH + 'olist_products_dataset.csv')
sellers = pd.read_csv (DATA_PATH + 'olist_sellers_dataset.csv')
order_reviews = pd.read_csv (DATA_PATH + 'olist_order_reviews_dataset.csv')
order_payments = pd.read_csv (DATA_PATH + 'olist_order_payments_dataset.csv')
geo = pd.read_csv (DATA_PATH + 'olist_geolocation_dataset.csv')
categories = pd.read_csv (DATA_PATH + 'product_category_name_translation.csv')

#Ver estrutura de dados
print ("Orders")
print (orders.info())
print ("/nCustomers")
print (customers.info())