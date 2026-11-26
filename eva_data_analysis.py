import csv
import datetime as dt
import json

import matplotlib.pyplot as plt

# https://data.nasa.gov/resource/eva.json (with modifications)
input_file = open('./eva-data.json', 'r', encoding="ascii")
output_file = open('./eva-data.csv','w', encoding="utf-8")
graph_file = 'cumulative_eva_graph.png'

fieldnames = ("EVA #", "Country", "Crew    ", "Vehicle", "Date", "Duration", "Purpose")

data=[]

for i in range(375):
    line=input_file.readline()
    print(line)
    data.append(json.loads(line[1:-1]))
#data.pop(0)
## Comment out this bit if you don't want the spreadsheet

output_csv_writer=csv.writer(output_file)

time = []
date =[]

j=0
for i in data:
    print(data[j])
    # and this bit
    output_csv_writer.writerow(data[j].values())
    if 'duration' in data[j].keys():
        duration=data[j]['duration']
        if duration == '':
            pass
        else:
            duration_hours_min=dt.datetime.strptime(duration,'%H:%M')
            duration_hours = dt.timedelta(hours=duration_hours_min.hour, minutes=duration_hours_min.minute, seconds=duration_hours_min.second).total_seconds()/(60*60)
            print(duration_hours_min,duration_hours)
            time.append(duration_hours)
            if 'date' in data[j].keys():
                date.append(dt.datetime.strptime(data[j]['date'][0:10], '%Y-%m-%d'))
                #date.append(data[j]['date'][0:10])

            else:
                time.pop(0)
    j+=1

duration_hours_min=[0]
for i in time:
    duration_hours_min.append(duration_hours_min[-1]+i)

date,time = zip(*sorted(zip(date, time)))


plt.plot(date,duration_hours_min[1:], 'ko-')
plt.xlabel('Year')
plt.ylabel('Total time spent in space to date (hours)')
plt.tight_layout()
plt.savefig(graph_file)
plt.show()
