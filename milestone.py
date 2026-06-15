# building a script that takes data in a list of dictionaries and runs each drug through lipinski's rule of 5 checks using functions

def collect_compound():
    name = input("Enter compound name: ")
    mw = float(input("Enter molecular weight(MW): "))
    logp = float(input("Enter logP value: "))
    hba = int(input("Enter number of hydrogen bond acceptors: "))
    hbd = int(input("Enter number of hydrogen bond donors: "))
    compound = { "MW": mw, "LogP": logp, "HBA": hba, "HBD": hbd}
    return name, compound

def collect_all_compounds():
    compound_library = {}

    while True:
        print("\n---Add a new compound ---")
        name,compound = collect_compound()
        compound_library[name] = compound  #add to the main dictionary
        again = input("Add another compound? (yes/no): ").strip().lower()
        if again != "yes":
            break
    return compound_library

def display_library(compound_library):
    print("\n===== Compound Library =====")
    for name, props in library.items(): 
        print(f"\nCompound: {name}")
        for key, value in props.items():
            print(f" {key}: {value}")    

def check_lipinski(library):
    print("\n=======Lipinski Rule of 5 result=======")   
    for name, props in library.items(): 
        print(f"\nCompound: {name}")

        mw_pass = props["MW"]<=500 
        logp_pass = props["LogP"] <= 5
        hba_pass = props["HBA"] <= 5
        hbd_pass = props["HBD"] <= 10

        print(f" MW: {props['MW']} {'Pass' if mw_pass else 'Fail'}")
        print(f" LogP: {props['LogP']} {'Pass' if logp_pass else 'Fail'}")
        print(f" HBA: {props['HBA']} {'Pass' if hba_pass else 'Fail'}")
        print(f" HBD: {props['HBD']} {'Pass' if hbd_pass else 'Fail'}")

        all_pass = mw_pass and logp_pass and hba_pass and hbd_pass
        print(f" Lipinski Result: {'Drug-like' if all_pass else 'Not drug-like'}")


 #---run the program---
library = collect_all_compounds()
display_library(library) 
check_lipinski(library)          



