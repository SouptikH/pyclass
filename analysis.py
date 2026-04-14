# Combining List and Loops

animals = ["Tiger","Elephant","Crow","Monkey","Zebra","Frog","Cow"]
gender = ["male","female","female","female","female","female","male","female","male","female","male","female","male","female","male","female","male","female","male","female","male","female","male","female","male","female","male","female"]

total_count = 0
male_count = 0
female_count = 0 

for index in range(0,len(gender)):

  total_count = total_count + 1

  if gender[index] == "male":
    male_count = male_count + 1

  if gender[index] == "female":
    female_count = female_count + 1  


print("Male Count = " + str(male_count))
print("Female Count = " + str(female_count))
print("Total Count = " + str(total_count))
print("%Females = " + str((female_count/total_count)*100)+"%")
print("%Males = " + str((male_count/total_count)*100)+"%")
