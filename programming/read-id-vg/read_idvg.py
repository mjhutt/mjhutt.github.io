import csv  #import module for reading and writing csv files

# initialize empty lists
idrain = []
vgs = []


# Input dataset
id_vg_file="nmos_idvg_vds_50mV.csv"

# Parse CSV dataset, convert string values to floating-point
# numbers, and store VGS and ID in separate lists for subsequent
# device characterization and parameter extraction.

with open(id_vg_file, "r") as file:
    data = csv.reader(file)
    next(data)
    for item in data:
        idrain.append(float(item[1]))
        vgs.append(float(item[0]))

# verify number of imported data points
print(len(vgs),len(idrain))

