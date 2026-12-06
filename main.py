import json
import csv
print("="*50)
print ("world city populaion")
print("="*50)
cities = [

{"city": "Tokyo", "country": "Japan", "continent": "Asia", "population": 13960000},

{"city": "Delhi", "country": "India", "continent": "Asia", "population": 11034555},

{"city": "Shanghai", "country": "China", "continent": "Asia", "population": 24183300},

{"city": "Mumbai", "country": "India", "continent": "Asia", "population": 12442373},

{"city": "Beijing", "country": "China", "continent": "Asia", "population": 21542000},

{"city": "New York", "country": "USA", "continent": "America", "population": 8336817},

{"city": "São Paulo", "country": "Brazil", "continent": "America", "population": 12325232},

{"city": "Mexico City", "country": "Mexico", "continent": "America", "population": 9209944},

{"city": "Lagos", "country": "Nigeria", "continent": "Africa", "population": 14862111},

{"city": "Cairo", "country": "Egypt", "continent": "Africa", "population": 10107125},

{"city": "London", "country": "UK", "continent": "Europe", "population": 9002488},

{"city": "Moscow", "country": "Russia", "continent": "Europe", "population": 12506468},

{"city": "Paris", "country": "France", "continent": "Europe", "population": 2161000},

{"city": "Sydney", "country": "Australia", "continent": "Oceania", "population": 5312000},

{"city": "Melbourne", "country": "Australia", "continent": "Oceania", "population": 5078193}

]
with open("cities.json", "w") as f:
    json.dump(cities, f, indent=2)
with open("cities.json", "r") as f:
    cities=json.load(f)
print("total cities",len(cities))
print("sample record",cities[0])
counts = {}
totals={}
for c in cities:
    continent = c["continent"]
    counts[continent] = counts.get(continent, 0) + 1
    totals[continent] = totals.get(continent, 0) + c["population"]
print("ciitities per continenets")
for name, count in sorted(counts.items()):
    print(name,":","*8"*count, count)
print("asian cities")
asian = [c for c in cities if c["continent"]=="Asia"]
for c in sorted(cities, key=lambda x: x["population"], reverse=True):
    if c["continent"]=="Asia":
        print(c["city"],",",round(c["population"]/1000000,2),"million")

top10=sorted(cities, key=lambda x: x["population"], reverse=True)[:10]
for rank,c in enumerate(top10,1):
    print(rank,".",c["city"],",",round(c["population"]/1000000,2),"million")
print("\nCONTINENT POPULATION")

for name, pop in sorted(totals.items(), key=lambda x: x[1], reverse=True):

    print(name, ":", round(pop / 1000000, 2), "M")

# STEP 7: EXPORT TOP 10 TO CSV

with open("top10_cities.csv", "w", newline="", encoding="utf-8") as f:

    writer = csv.DictWriter(f, fieldnames=["rank", "city", "country", "continent", "population"])

    writer.writeheader()

for rank, c in enumerate(top10, 1):

    writer.writerow({"rank": rank, **c})

# STEP 8: SUMMARY

print("\nSUMMARY")

print("Most populated:", max(cities, key=lambda x: x["population"])["city"])

print("Least populated:", min(cities, key=lambda x: x["population"])["city"])

print("Total cities:", len(cities))

print("Files created: cities.json, top10_cities.csv")