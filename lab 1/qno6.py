student={
    "name":"gemma",#keys(name,roll,marks)
    "roll": 20 , 
    "marks": 90
    }

for key, value in student.items():
    print(f"{key}:{value}")

#note:at first key gets name and then the value (gemma), then key gets roll and the value 20 and so on
#if two values written for the same key , seocnd overrides the first