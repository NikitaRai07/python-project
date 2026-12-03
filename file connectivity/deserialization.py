# deserialization

import json
json_var = """
{
    "country": {
    "name" : "INDIA",
    "Language_spoken": [
      {
        "names": ["hindi","english","bengali","telugu"]
       }
                        ]
                 }
}
"""

var = json.loads(json_var)
print(var)
