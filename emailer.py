import win32com.client as win32
import re
from json_handler import JSONReader


class Emailer:
    def __init__(self, subject, body, attachmentPath, jsonFile):
        self.subject = subject
        self.body = body
        self.attachmentPath = attachmentPath
        self.jsonFile = jsonFile

        # construct Outlook application instance
        olApp = win32.Dispatch('Outlook.Application')
        # olNS = olApp.GetNameSpace('MAPI')

        # construct the email item object
        mailItem = olApp.CreateItem(0)
        mailItem.Subject = str(subject)
        mailItem.BodyFormat = 1
        mailItem.Body = str(body)
        mailItem.To = Emailer.stringBuilder(jsonFile)
        if attachmentPath is None:
            pass
        else:
            try:
                mailItem.Attachments.Add(attachmentPath)
            except:
                raise FileNotFoundError
        mailItem.Display()
        # mailItem.Save()
        # mailItem.Send()

    def stringBuilder(self):
        # verifies that value passed as file is valid input and file
        if type(self) != str:
            raise TypeError
        else:
            try:
                jsonContents = JSONReader(self)
            except:
                raise FileNotFoundError

        recipients = jsonContents.mydict()
        emailStr = ""
        regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,7}\b'

        # reads emails and concat to string in Outlook acceptable format if emails are la.gov emails
        for recipient in recipients:
            if re.fullmatch(regex, recipients[recipient]):
                tempStr = recipients[recipient]
                if tempStr[-7:] != '@la.gov':
                    raise ValueError
                else:
                    emailStr += tempStr + '; '
            else:
                raise ValueError
        return emailStr
