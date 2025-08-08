# Creating a dictionary with tuples and list
info={
    "name":"Rohan Bhandari",
    "age":20,
    "weight":68.5,
    "Favchar":'5',
    "isHandsome":True,
    "Marks":[98,33,45,12,97],
    "Grade":('A','F','E','G','Z')
} 

info["name"]="Rikita Bhandari"# Changing the value of the key
info["brother"]="Rohan" #Adding a new key to the dictionary
print(info) # Printing the whole dictionary
print(info["name"])# Accesing key from the dictionary
 
# Nested Dictionaries
   
Anime={
"Rating":9.9,
"No of Episodes":1130,
"Name":{
    "Main Character":"Monkey.D.Luffy",
    "Main Villain":"Imu Sama",
    "Vice-Captain":"Ronooa Zoro",
    "Cook":"Vinsmoke Sanji"
}
}
print(Anime)
print(Anime["Name"]["Cook"]) # Accesing the element of the nested dictionary
print(Anime.keys()) # Returns all keys
print(Anime.values()) # Returns all values
pair=list(Anime.items()) # Returns all key, val pairs as tup les
print(pair[2])
print(Anime.get("Rating")) # Returns the value of the key according to the value
Add={"Ranking":1}
Anime.update(Add) #Add elements in the dictionary
print(Anime)
  
#Sets

Set={"Rohan Bhandari",'2',5,5.55} #Sets doesnt count the same value
Sett={"King",'R',555,0.5,5}
print(Set.union(Sett)) # Union
print(Set.intersection(Sett)) # Intersection Both like basic maths)
print(Set)
Set.add(55)
Set.add((22,33,44)) # We can add tuple but not list dictionary
Set.remove('2') # Removes an element
print(Set.pop()) # Removes random element of the Set
print(Set)

#Practice Questions

Subjects={
    "python","java","C++","python","javascript","java","python"
,"java","C++","C"}
print(len(Subjects))

marks={
}
marks1=int(input("Enter: "))
Add1={"Chemistry":marks1}
marks.update(Add1)
marks2=int(input("Enter: "))
Add2={"Maths":marks2}
marks.update(Add2)
marks3=int(input("Enter: "))
Add3={"English":marks3}
marks.update(Add3)
print(marks)


