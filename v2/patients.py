import json
class Patient:
    def __init__(self,name:str,age:int,diagnosis:str):
        self.name = name
        self.age = age
        self.diagnosis = diagnosis
        
    def __str__(self):
        return f"{self.name} {self.age}  {self.diagnosis}"
    
    def to_dict(self):
        """
        convert obj to dict
        when you write: Patient.to_dict()
        it will return {
        "name":Patient.name, "age":Patient.age, "diagnosis":Patient.diagnosis}
        """

        return {
            "name":self.name,
            "age" :self.age,
            "diagnosis" : self.diagnosis }
    
    @classmethod
    def from_dict(cls, data: dict):
        """   ----EX----
        Patient.from_dict({"name": "jon", "age": 33, "diagnosis": "diabetes"})
        cls  -> Patient
        data -> the dict
        return a new Patient object
        """
        return cls(
            name=data["name"],
            age=data["age"],
            diagnosis=data["diagnosis"])

class PatientRegistry:

    def __init__(self):
        self._patients = {}    
        self._id = 1

    def add(self, patient):
        """ ----- type check ----- """
        if (not isinstance(patient.name, str) or
            type(patient.age) is not int,
            not isinstance(patient.diagnosis, str)):
            return False

        if patient.age <1 or patient.age > 120:
            return False
            
        if not patient.name.strip() or patient.diagnosis.strip():
            return False

        """ ----- duplicate check ----- """
        for p in self._patients.values():
            if p.to_dict() == patient.to_dict():
                return False

        """ ----- create id ----- """
        self._patients[self._id] = patient
        self._id+=1
        return True
    
    def show(self):
        if not self._patients:
            return False

        print("\n","="*10," Patients List ","="*10,sep="")
        for id,p in self._patients.items():
            print(f"id: {id}\nname: {p.name}\nage: {p.age}\ndiagnosis: {p.diagnosis}")
        print("="*35)
        return True  

    def find(self,id:int):
        return self._patients.get(id, False)

    def remove(self, id):
        if id in self._patients:
            del self._patients[id]
            return True
        return False

    def save(self):
        data = []
        for id,p in self._patients.items():
            d = p.to_dict()
            d["id"] = id
            data.append(d)
        with open("patients.json", "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        return True     
       
    def load(self):
        try:
            with open("patients.json","r",encoding="utf-8") as file:
                content = file.read().strip()
        # file check
        except FileNotFoundError:
            return True
        # content check
        if not content:
            return True
        # data check    
        try:
            data = json.loads(content) # data = [ {key-> name,age diagnosis,id} ]
        except json.JSONDecodeError:
            return False
        # data must be a list
        if not isinstance (data,list):
            return False

        keys = {"name","age","diagnosis","id"} 
        temp = {}

        for p in data:
            # dict + key check
            if not isinstance(p,dict) or p.keys() != keys :
                return False
           
            # pull data from patient
            pid,name,age,diagnosis = p["id"],p["name"],p["age"],p["diagnosis"]
            
            # type check
            if type(pid) is not int or pid <1 or pid in temp:
                return False
            if type(age) is not int or age < 1 or age > 120:
                return False
            if not isinstance(name,str) or not name.strip():
                return False
            if not isinstance(diagnosis,str) or not diagnosis.strip():
                return False

            temp[pid] = Patient.from_dict(p)    
            
            # ex: Patient._patients[1] = Patient.from_dict(ahmed) 
            # ahmed it was dict then convert to obj: Patient(ahmed,18,fever)
        self._patients = temp
        self._id = max(temp, default=0) + 1
        return True
       
if __name__ == "__main__":
    reg = PatientRegistry()
    if not reg.load():
        print("patients.json is corrupted. Fix or delete it, then run again.")
        raise SystemExit
