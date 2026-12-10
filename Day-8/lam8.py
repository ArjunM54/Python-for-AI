import pandas as pd

data = {
    "Names" : ["Arjun","Abishek","Dharanee","Eshwar","Gunalan","Kavi","Rithish","Vela"],
    "Marks" : [98,87,89,82,96,99,91,85]
}

result=pd.DataFrame(data)

print(result)

result["Bonus-mark"] = result["Marks"].apply(lambda x:x+5)

print(result)

result["Grade"] = result["Marks"].apply(lambda x : 
                                        "A" if x>=95 else 
                                            "B" if x>=90 else "c"
                                        )
print(result)