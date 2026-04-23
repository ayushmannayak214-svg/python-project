#semester result
grades=[]
credits=[]
creditpoint=[]
print ("Hey dude test check ur semester result")

cycle=input("Enter the cycle(phy/chem):")

if cycle=="phy":
    subjects= ["BEE(theory)", "PHY(theory)", "MATHS", "PCDS (theory)", "BCE", "UHV", "BEE(lab)", "PHY(lab)", "PCDS (lab)","EGD(lab)", "YOGA"]
elif cycle=="chem":
    subjects= ["BE(theory)", "CHEM(theory)", "MATHS", "ETW (theory)", "BME", "EM", "BE(lab)","CERW(lab)","CHEM(Lab)","WDM(lab)","NCC"]
for sub in subjects:
    g=input(f"Enter the grades of {sub}:")
    grades.append(g)
    if sub in ["PHY(theory)", "MATHS", "PCDS (theory)","CHEM(theory)", "MATHS", "EM"]:
        credit=3
    if sub in ["BE(theory)", "BEE(theory)", "ETW (theory)", "BCE", "UHV", "BME"]:
        credit=2
    if sub in ["BEE(lab)", "PHY(lab)", "PCDS (lab)","EGD(lab)","WDM(lab)","BE(lab)","CERW(lab)","CHEM(Lab)",]:
        credit=1.5
    if sub in ["YOGA", "NCC"]:
        credit=1
    credits.append(credit)

for i in range(len(subjects)):
    grade=grades[i]
    cred=credits[i]
    if grade=="O":
        point=10 
    elif grade=="A":
        point=9
    elif grade=="B":         
        point=8
    elif grade=="C":       
        point=7
    elif  grade=="D":      
        point=6
    elif grade=="P": 
        point=5 
    elif grade=="F":
        point=0
    else:
        print("Invalid grade")
    credpoint=cred*point
    creditpoint.append(credpoint)
    total=sum(creditpoint)
    print(f"Grades of {subjects[i]} is {grade}, credit is {cred}")
sgp=total/22
print("SGPA is ",sgp)