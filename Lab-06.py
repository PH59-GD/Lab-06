import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
#20 - 30 rows
#Must be done before 3PM!!!

Data_File = pd.read_csv("data01.csv")

#M_house_value = Data_File['median_house_value'].median

for x in Data_File.index:
    if(Data_File.loc[x, 'median_house_value']):
        Data_File.loc[x, 'median_house_value'] = x.median


print(Data_File['median_house_value'])
#print(M_house_value)
#Median_Rooms = np.where(Data_File['total_rooms'] < 500, Data_File['total_rooms'].median, None )


print(Data_File['median_house_value'])