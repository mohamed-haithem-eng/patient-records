from patients import Patient, PatientRegistry
def main():
    reg = PatientRegistry()
    if not reg.load():
        print("patients json is corrupted.fix the file")
        raise SystemExit


    while True:
        print("\n1 - add\n2 - show\n3 - search\n4 - delete\n5 - exit")
        while True: # input check
            try:
                choice = int(input("\n=====> Enter num: "))    
            except ValueError:
                print("Plz Enter just num")
                continue
            
            if  choice < 1 or choice > 5:
                    print("Plz Enter 1-5")
                    continue
            break
        
        # ---add---
        if choice == 1:
            print("note! Name must be string not 123 or wrong valid") 
            while True: # name
                name = input("Enter name: ").strip()
                if not name:
                    print("plz Enter name")
                elif name.isdigit():
                    print("Name coannot contain num only")
                else:
                    break
            
            while True: # age
                try:
                    age = int(input("Enter age: "))
                except ValueError:
                    print("Plz enter num only")
                    continue
                if age < 1 or age > 120:
                    print("Age must be from 1-120")
                    continue
                break

            while True: # diagnosis
                diagnosis = input("Enter diagnosis: ").strip()
                if not diagnosis:
                    print("plz Enter diagnosis")
                elif diagnosis.isdigit():
                    print("Diagnosis coannot contain num only")
                else:
                    break
            
            if reg.add(Patient(name,age,diagnosis)):
                reg.save()
                print("Patient Added Successfully")
            else:
                print("Patient was not Adedd")

        # ---show---
        elif choice == 2:
            if not reg.show():
                print("list is empty")

        # ---search---
        elif choice == 3:
            while True:
                try:
                    p_id = int(input("Enter id for found Patient: "))
                except ValueError:
                    print("plz enter num only")
                    continue
                if p_id == 0:
                    break
                patient = reg.find(p_id)
                if not patient:
                    print("id not found in the list")
                    continue
                print("\n","="*20,sep="")
                print("Patient found:")
                print(patient)
                print("="*20)
                break

        # ---delete---
        elif choice == 4:
            if not reg.show():
                print("list is empty")
                continue
            while True:
                try:
                    p_id = int(input("Enter id for delete Patient: "))
                except ValueError:
                    print("plz enter num only")
                    continue
                if p_id == 0:
                    break
                if reg.remove(p_id):
                    reg.save()
                    print("Patient deleted successfully:")    
                    break
                
                print("id not found in the list")
                        
        # ---Exit---
        elif choice == 5:
            print("Good bye")
            break

if __name__ == "__main__":
    main()