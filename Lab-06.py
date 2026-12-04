import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

TR = [] #Total Rooms
HA = [] #Housing Age
MI = [] #Median Income
MHV = [] #Median house value
#20 - 30 rows
#Must be done before 3PM!!!
Room_median = 0
Data_File = pd.read_csv("data01.csv")

#------------------------------------

#print(Data_File['median_house_value'])
Median_House_V = np.median(Data_File['median_house_value'])
print("Median of the ''median_house_value'' column: "+str(Median_House_V))

#------------------------------------

for g in Data_File.index:
    
    if(Data_File.loc[g, 'total_rooms'] < 500):
        
        TR.append(Data_File.loc[g, 'total_rooms'])

Amount_Rooms = len(TR)

Room_median = np.median(TR)

for x in Data_File.index:
    if(Data_File.loc[x, 'total_rooms'] < 500):
        Data_File.loc[x, 'total_rooms'] = Room_median
print("")
print(str(Amount_Rooms)+" Rooms were less than 500 and were replaced with: "+str(Room_median))
print(Data_File['total_rooms'])
print("")

#------------------------------------

for e in Data_File.index:
    
    if(Data_File.loc[e, 'housing_median_age'] < 25):
        HA.append(Data_File.loc[e, 'housing_median_age'])
Median_Age = np.median(HA)
print("Median age under 25: "+str(Median_Age))
print(Data_File[Data_File['housing_median_age'] < 25])

#------------------------------------

for k in Data_File.index:
    if(Data_File.loc[k, 'median_income']):
        MI.append(float(Data_File.loc[k, 'median_income']))
for t in Data_File.index:
    if(Data_File.loc[t, 'median_house_value']):
        MHV.append(float(Data_File.loc[t, 'median_house_value']))
MI.sort()
MHV.sort()
#print(MI)
plt.xlabel("Median Income")
plt.ylabel("Median House Value")
plt.plot(MI, MHV)
plt.show()
