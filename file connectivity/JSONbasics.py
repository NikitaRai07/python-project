# convert into json
import json
food_ratings = {"organic dog food": 2,"human food": 10}

json.dumps(food_ratings)
print(food_ratings )

# making person into json using json dump but person type is dictionary 

person  = {"name":"anikta",
           "isTall":"true",
           "hobbies":["eating","sleeping","traveling"],
           "age":20,
           "address": {
               "work":None,
               "home":["india","delhi"]
           },
           "friends":[
               {
                   "name":"divya",
                   "hobbies":["eating","sleeping","reading"]
               },
               {
                   "name":"sneha",
                   "hobbies":["running","swimming"]
               }
           ]
 
}

with open("hello_person.json",mode = "w",encoding ="utf-8") as write_file:
   json.dump(person,write_file)