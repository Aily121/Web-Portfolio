#! /usr/bin/python3
# This script will read a file that records rainfall for different date
import math

# return the average rain
def average_rain(file):
    count = 0
    total = 0
    for line in file:
        date, rain = line.split()
        rain = int(rain)
        count += 1
        total += rain
    average = round(total / count , 2)
    return average
        

# return the maximum raining date
def max_rain_date(file):
    max_rain = 0
    max_date = ""
    for line in file:
        date, rain = line.split()
        rain = int(rain)
        if rain > max_rain:
            max_rain = rain
            max_date = date
    return max_rain, max_date

# THIS IS TEST CODE
FILENAME = "rainfall.txt"
file = open(FILENAME, "r")
average = average_rain(file)
print(average)
file.close()
file = open(FILENAME, "r")
max_rain_date(file)
file = open(FILENAME, "r")
max_rain, max_date = max_rain_date(file)
print(max_rain, max_date)
