#monty hall problem 

import random 
correct=0
incorrect=0
chosendoor=""
doors = ["A","B","C"]

for i in range(100):
	gooddoor=random.select(doors)
	chosendoor=random.select(doors)
	otherdoors=[]
	for j in doors:
		if j!=chosendoor:
			otherdoors.append(j)
	for k in otherdoors:
		if k!=gooddoor:
			otherdoors.del(k)
		break
	for l in otherdoors:
		chosendoor=l
	if chosendoor==gooddoor:
		correct+=1
	else:
		incorrect+=1

print("Correct:",str(correct), Incorrect:",str(incorrect), "Percentage correct: ", str((correct/incorrect)*100))