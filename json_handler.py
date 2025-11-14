import json

class JSONReader:
    #open JSON file
    def __init__(self, jsonFile):
        self.jsonFile = jsonFile
        
        JSONReader.mydict(self)
        
    def mydict(self):
        file = open(self.jsonFile)

    #returns JSON object as dictionary
        data = json.load(file)

    #stores dictionary contents
        recipients = data['Email Recipients']

    #closing JSON file
        file.close()
        return recipients
    

    
