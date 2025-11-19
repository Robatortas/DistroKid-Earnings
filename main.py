# Before doing anything, downlaod your earnings tsv file from DistroKid's site.
path = 'DistroKid_Earnings/DistroKid_1763562561212.tsv' # just change this to the location of your tsv file
start = '2025-07-01' # change this to your desired start date in the format 'YYYY-MM-DD'
end = '2025-12-31'   # change this to your desired end date in the format 'YYYY-MM-DD'

f = open(path, 'r')
content = f.read()
f.close()
lines = content.split('\n')

def getTotalEarnings():
    total = 0.0
    for i in range(1, len(lines)-1):
        total += float(lines[i].split('\t')[13])
    return total

def payPerDeltaTime():
    total = 0.0
    for i in range(1, len(lines)-1):
        date = lines[i].split('\t')[1]
        if start <= date <= end:
            total += float(lines[i].split('\t')[13])
    return total

sign = ''
for i in range(len(lines)-1):
    lines[i] = lines[i].strip()
    sign = '$' if i > 0 else ''
    print(f"{sign}{lines[i].split('\t')[13]}")

print(f"\nTotal Earnings: ${getTotalEarnings()}")
print(f"Earnings from {start} to {end}: ${payPerDeltaTime()}")