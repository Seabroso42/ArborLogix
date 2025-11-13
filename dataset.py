import numpy as np
import matplotlib.pyplot as plt
import scipy as sci
import pandas as pd

file_path ="database/Indoor_Plant_Health_and_Growth_Factors.csv"

data_frame = pd.read_csv(file_path, delimiter=',', encoding='ascii')

print(data_frame.head())


