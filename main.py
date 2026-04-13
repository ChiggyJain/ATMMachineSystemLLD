from enum import Enum
import time
from abc import ABC, abstractmethod
import math
import uuid
import copy


# Why str, Enum
# JSON serialization works directly
# No need to manually convert .value
class ATMStatus(str, Enum):
    IDLE = "IDLE"
    CARD_INSERTED = "CARD_INSERTED"
    AUTHENTICATED = "AUTHENTICATED"
    DISPENSE_CASH = "DISPENSE_CASH"

# account details and card details are separate, as one account can have multiple cards, and one card can be linked to multiple accounts (joint accounts)
class Account:

    def __init__(self, account_number: str, balance: int):
        self.account_number = account_number
        self.balance = balance

    def getAccountNumber(self) -> str:
        return self.account_number
    
    def getAccountBalance(self) -> int:
        return self.balance

# card details and account details are separate, as one account can have multiple cards, and one card can be linked to multiple accounts (joint accounts)
class Card:

    def __init__(self, card_number: str, account_class_obj: Account):
        self.card_number = card_number
        self.account_class_obj = account_class_obj

    def getCardNumber(self) -> str:
        return self.card_number
    
    def getAccount(self) -> Account:
        return self.account_class_obj
    

# single atm class details
class ATM:
    
    def __init__(self, atm_id: str, twoThousandNoteCount: int, fiveHunderedNoteCount: int, hunderedNoteCount: int):
        self.atm_id = atm_id
        self.totalCashAvailable = (twoThousandNoteCount * 2000) + (fiveHunderedNoteCount * 500) + (hunderedNoteCount * 100)
        self.twoThousandNoteCount = twoThousandNoteCount
        self.fiveHunderedNoteCount = fiveHunderedNoteCount
        self.hunderedNoteCount = hunderedNoteCount
        self.status = ATMStatus.IDLE
    

    def getATMId(self) -> str:
        return self.atm_id
    
    def getATMBalance(self) -> int:
        return self.totalCashAvailable
    
    def getATMStatus(self) -> ATMStatus:
        return self.status
    
    def getTwoThousandNoteCount(self) -> int:
        return self.twoThousandNoteCount

    def getFiveHunderedNoteCount(self) -> int:
        return self.fiveHunderedNoteCount
    
    def getHundredNoteCount(self) -> int:
        return self.hunderedNoteCount 


    def setATMBalance(self, newBalance: int):
        if newBalance < 0:
            raise ValueError("ATM balance cannot be negative")
        self.totalCashAvailable = newBalance 

    def setATMStatus(self, newStatus: ATMStatus):
        self.status = newStatus

    def setTwoThousandNoteCount(self, newCount: int):
        if newCount < 0:
            raise ValueError("Note count cannot be negative")
        self.twoThousandNoteCount = newCount

    def setFiveHunderedNoteCount(self, newCount: int):
        if newCount < 0:
            raise ValueError("Note count cannot be negative")
        self.fiveHunderedNoteCount = newCount
    
    def setHundredNoteCount(self, newCount: int):
        if newCount < 0:
            raise ValueError("Note count cannot be negative")
        self.hunderedNoteCount = newCount
    

# repository class to manage multiple ATMs, in-memory storage for simplicity
class ATMRepository:

    def __init__(self):
        self.atm_dict = {}
    
    def addATM(self, atm: ATM):
        self.atm_dict[atm.getATMId()] = atm
    
    def getATM(self, atm_id: str) -> ATM:
        if atm_id not in self.atm_dict:
            raise ValueError("ATM not found")
        return self.atm_dict[atm_id]
    
    def updateATM(self, atm: ATM):
        if atm.getATMId() not in self.atm_dict:
            raise ValueError("ATM not found")
        self.atm_dict[atm.getATMId()] = atm

    def updateATMStatusById(self, atm_id: str, newStatus: ATMStatus):
        if atm_id not in self.atm_dict:
            raise ValueError("ATM not found")
        self.atm_dict[atm_id].setATMStatus(newStatus)

    

    