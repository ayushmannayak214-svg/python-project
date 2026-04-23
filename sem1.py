#semester result
grades=[]
credits=[]
creditpoint=[]
name=input("Can i get ur name please:")
n=name.capitalize()
subjects= ["Discrete Maths", "Applied Engineering", "E.V.S", "Intro to Bio","Cell Bio", "IKS"]
for sub in subjects:
    gr=input(f"Enter the grades of {sub}:")
    g=gr.capitalize()
    grades.append(g)
    if sub in ["Discrete Maths", "Applied Engineering", "Intro to Bio","IKS"]:
        credit=3
    if sub in ["E.V.S", "Cell Bio"]:
        credit=4
    credits.append(credit)

for i in range(len(subjects)):
    grade=grades[i]
    cred=credits[i]
    if grade=="O":
        point=10 
    elif grade=="E":
        point=9
    elif grade=="A":         
        point=8
    elif grade=="B":       
        point=7
    elif  grade=="C":      
        point=6
    elif grade=="D": 
        point=5 
    elif grade=="F":
        print("Congratulations! You have failed dear. Repeat the same cycle next semester")
        break
    else:
        print("Invalid grade")
    credpoint=cred*point
    creditpoint.append(credpoint)
    total=sum(creditpoint)
    #print(f"Grades of {subjects[i]} is {grade}, credit is {cred}")
sgp=total/20
print(n,"your SGPA is ",sgp)