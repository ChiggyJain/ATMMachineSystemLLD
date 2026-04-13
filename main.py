from enum import Enum
import time
from abc import ABC, abstractmethod
import math
import uuid
import copy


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
    
    def saveATM(self, atm: ATM):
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

    
# state pattern implementation for atm states, each state will have its own class and will implement the ATMState interface, 
# this will help in managing the state transitions and operations based on the current state of the atm machine    
class ATMState(ABC):

    @abstractmethod
    def insertCard(card):
        pass

    @abstractmethod
    def enterPin(pin):
        pass

    @abstractmethod
    def selectOption(option):
        pass

    @abstractmethod
    def dispenseCash(amount):
        pass

    @abstractmethod
    def ejectCard():
        pass

    @abstractmethod
    def getATMStatus():
        pass


class IdleState(ATMState):

    def __init__(self, atm_machine_class_obj):
        self.atm_machine_class_obj = atm_machine_class_obj

    def insertCard(self, card: Card):
        self.atm_machine_class_obj.currentCard = card
        print(f"Card-No: {card.getCardNumber()} inserted into ATM-ID: {self.atm_machine_class_obj.atmId} machine")
        self.atm_machine_class_obj.setState(CardInsertedState(self.atm_machine_class_obj))
            
    def enterPin(self, pin):
        print(f"No card inserted")
    
    def selectOption(self, option):
        print(f"No card inserted")
    
    def dispenseCash(self, amount):
        print(f"No card inserted")
    
    def ejectCard(self):
        print(f"No card inserted")
    
    def getATMStatus(self):
        return ATMStatus.IDLE
    

class CardInsertedState(ATMState):

    def __init__(self, atm_machine_class_obj):
        self.atm_machine_class_obj = atm_machine_class_obj

    def insertCard(self, card: Card):
        print(f"Card already inserted, cannot insert another card")
    
    def enterPin(self, pin):
        if pin == "1234":
            print("Pin entered is correct and authenticated")
            self.atm_machine_class_obj.setState(AuthenticatedState(self.atm_machine_class_obj))
        else:
            raise ValueError("Incorrect pin entered")
    
    def selectOption(self, option):
        print(f"Enter pin first")
    
    def dispenseCash(self, amount):
        print(f"Enter pin first before dispensing cash")
    
    def ejectCard(self):
        print(f"Card ejected from ATM-ID: {self.atm_machine_class_obj.atmId} machine")
        self.atm_machine_class_obj.currentCard = None
        self.atm_machine_class_obj.setState(IdleState(self.atm_machine_class_obj))
    
    def getATMStatus(self):
        return ATMStatus.CARD_INSERTED
    

class AuthenticatedState(ATMState):

    def __init__(self, atm_machine_class_obj):
        self.atm_machine_class_obj = atm_machine_class_obj

    def insertCard(self, card: Card):
        print(f"Card already inserted")
    
    def enterPin(self, pin):
        print(f"Pin already entered and authenticated")
    
    def selectOption(self, option):
        print(f"Option selected: withdrawal")
        self.atm_machine_class_obj.setState(DispenseCashState(self.atm_machine_class_obj))
    
    def dispenseCash(self, amount):
        print(f"Select option first before dispensing cash")
    
    def ejectCard(self):
        print(f"Card ejected from ATM-ID: {self.atm_machine_class_obj.atmId} machine")
        self.atm_machine_class_obj.currentCard = None
        self.atm_machine_class_obj.setState(IdleState(self.atm_machine_class_obj))
    
    def getATMStatus(self):
        return ATMStatus.AUTHENTICATED
    


class DispenseCashState(ATMState):

    def __init__(self, atm_machine_class_obj):
        self.atm_machine_class_obj = atm_machine_class_obj
        self.chain = CashDispenserChainBuilder.buildChain()

    def insertCard(self, card: Card):
        print(f"Transaction in progress, cannot insert another card")
    
    def enterPin(self, pin):
        print(f"Already authenticated, cannot enter pin again")
    
    def selectOption(self, option):
        print(f"Option already selected")
    
    def dispenseCash(self, amount):
        current_atm_balance = self.atm_machine_class_obj.atm_class_obj.getATMBalance()
        account_balance = self.atm_machine_class_obj.currentCard.getAccount().getAccountBalance()
        if amount > current_atm_balance:
            print(f"ATM does not have sufficient balance to dispense cash, please try a lower amount or another ATM")
            self.ejectCard()
        elif amount > account_balance:
            print(f"Account does not have sufficient balance to withdraw cash, please try a lower amount")
            self.ejectCard()
        else:
            if self.chain.canDispense(self.atm_machine_class_obj.atm_class_obj, amount):
                self.chain.dispense(self.atm_machine_class_obj.atm_class_obj, amount)
                # deduct from the atm cash and account balance
                new_atm_balance = self.atm_machine_class_obj.atm_class_obj.getATMBalance() - amount
                self.atm_machine_class_obj.atm_class_obj.setATMBalance(new_atm_balance)
                new_account_balance = self.atm_machine_class_obj.currentCard.getAccount().getAccountBalance() - amount
                self.atm_machine_class_obj.currentCard.getAccount().balance = new_account_balance
                print(f"Cash dispensed: {amount}")
                self.ejectCard()
            else:
                print(f"ATM cannot dispense the requested amount with available denominations, please try a different amount")
                self.ejectCard()

    
    def ejectCard(self):
        print(f"Card ejected from ATM-ID: {self.atm_machine_class_obj.atmId} machine")
        self.atm_machine_class_obj.currentCard = None
        self.atm_machine_class_obj.setState(IdleState(self.atm_machine_class_obj))
    
    def getATMStatus(self):
        return ATMStatus.DISPENSE_CASH


# abstract class for cash dispenser, this will be used to create concrete classes 
# for each denomination of cash dispenser, and a chain of responsibility will be created to dispense cash based on the available denominations in the atm
class CashDispenser(ABC):

    @abstractmethod
    def setNextDispenser(self, nextDispenser):
        pass

    @abstractmethod
    def canDispense(self, atm_class_obj: ATM, amount: int) -> bool:
        pass

    @abstractmethod
    def dispense(self, atm_class_obj: ATM, amount: int):
        pass

class TwoThousandDispenser(CashDispenser):

    def __init__(self):
        self.nextCashDispenser = None

    def setNextDispenser(self, nextDispenser):
        self.nextCashDispenser = nextDispenser

    def canDispense(self, atm_class_obj: ATM, amount: int) -> bool:
        count = atm_class_obj.getTwoThousandNoteCount()
        notes = int(min(amount/2000, count))
        remainder = amount - notes * 2000
        return remainder == 0 or (self.nextCashDispenser!=None and self.nextCashDispenser.canDispense(atm_class_obj, remainder))

    def dispense(self, atm_class_obj: ATM, amount: int):
        count = atm_class_obj.getTwoThousandNoteCount()
        notes = int(min(amount / 2000, count))
        atm_class_obj.setTwoThousandNoteCount(count - notes)
        remainder = amount - notes * 2000
        if(notes > 0):
            print(f"Dispensed {notes} notes of 2000")
        if(remainder > 0 and self.nextCashDispenser!=None):
            self.nextCashDispenser.dispense(atm_class_obj, remainder)
        


class FiveHunderedDispenser(CashDispenser):

    def __init__(self):
        self.nextCashDispenser = None

    def setNextDispenser(self, nextDispenser):
        self.nextCashDispenser = nextDispenser

    def canDispense(self, atm_class_obj: ATM, amount: int) -> bool:
        count = atm_class_obj.getFiveHunderedNoteCount()
        notes = int(min(amount/500, count))
        remainder = amount - notes * 500
        return remainder == 0 or (self.nextCashDispenser!=None and self.nextCashDispenser.canDispense(atm_class_obj, remainder))

    def dispense(self, atm_class_obj: ATM, amount: int):
        count = atm_class_obj.getFiveHunderedNoteCount()
        notes = int(min(amount / 500, count))
        atm_class_obj.setFiveHunderedNoteCount(count - notes)
        remainder = amount - notes * 500
        if(notes > 0):
            print(f"Dispensed {notes} notes of 500")
        if(remainder > 0 and self.nextCashDispenser!=None):
            self.nextCashDispenser.dispense(atm_class_obj, remainder)


class OneHunderedDispenser(CashDispenser):

    def __init__(self):
        self.nextCashDispenser = None

    def setNextDispenser(self, nextDispenser):
        self.nextCashDispenser = nextDispenser

    def canDispense(self, atm_class_obj: ATM, amount: int) -> bool:
        count = atm_class_obj.getHundredNoteCount()
        notes = int(min(amount/100, count))
        remainder = amount - notes * 100
        return remainder == 0 or (self.nextCashDispenser!=None and self.nextCashDispenser.canDispense(atm_class_obj, remainder))

    def dispense(self, atm_class_obj: ATM, amount: int):
        count = atm_class_obj.getHundredNoteCount()
        notes = int(min(amount / 100, count))
        atm_class_obj.setHundredNoteCount(count - notes)
        remainder = amount - notes * 100
        if(notes > 0):
            print(f"Dispensed {notes} notes of 100")
        if(remainder > 0 and self.nextCashDispenser!=None):
            self.nextCashDispenser.dispense(atm_class_obj, remainder)


# builder class to create the chain of responsibility for cash dispensers, 
# this will be used in the DispenseCashState class to dispense cash based on the available denominations in the atm
class CashDispenserChainBuilder:

    @staticmethod
    def buildChain() -> CashDispenser:
        twoThousandDispenser = TwoThousandDispenser()
        fiveHunderedDispenser = FiveHunderedDispenser()
        oneHunderedDispenser = OneHunderedDispenser()
        twoThousandDispenser.setNextDispenser(fiveHunderedDispenser)
        fiveHunderedDispenser.setNextDispenser(oneHunderedDispenser)
        return twoThousandDispenser


# factory class to return the current state object based on the atm status, this will be used in the ATMMachine 
# class to set the current state object and perform operations accordingly
class ATMStateFactory:
        
    @staticmethod
    def getATMState(atm_status: ATMStatus, atm_machine_class_obj) -> ATMState:
        if atm_status == ATMStatus.IDLE:
            return IdleState(atm_machine_class_obj)
        elif atm_status == ATMStatus.CARD_INSERTED:
            return CardInsertedState(atm_machine_class_obj)
        elif atm_status == ATMStatus.AUTHENTICATED:
            return AuthenticatedState(atm_machine_class_obj)
        elif atm_status == ATMStatus.DISPENSE_CASH:
            return DispenseCashState(atm_machine_class_obj)
        else:
            raise ValueError("Invalid ATM status")
        

# class at machine level to interact with the atm, this will have the state object 
# and atm repository object to perform operations and update states accordingly    
class ATMMachine():

    def __init__(self, atmId: str, atm_repository_class_obj: ATMRepository):
        self.atmId = atmId
        self.atm_class_obj = atm_repository_class_obj.getATM(atmId)
        self.atm_repository_class_obj = atm_repository_class_obj
        self.atm_state_class_obj = ATMStateFactory.getATMState(self.atm_class_obj.getATMStatus(), self)

    def insertCard(self, card: Card):
        self.atm_state_class_obj.insertCard(card)
    
    def enterPin(self, pin):
        self.atm_state_class_obj.enterPin(pin)
    
    def selectOption(self, option):
        self.atm_state_class_obj.selectOption(option)
    
    def dispenseCash(self, amount):
        self.atm_state_class_obj.dispenseCash(amount)
    
    def ejectCard(self):
        self.atm_state_class_obj.ejectCard()
    
    def getATMStatus(self):
        pass

    def setState(self, newState: ATMState):
        self.atm_state_class_obj = newState
        self.atm_class_obj.setATMStatus(newState.getATMStatus())




def Demo():
    
    # created sample account, card
    card_class_obj = Card("CardNo11", Account("AccountNo11", 5000))
   
    # created atm object and added into atm repository
    atm_class_obj1 = ATM("ATM1", 5, 5, 20)
    atm_class_obj1 = ATM("ATM2", 0, 2, 5)
    atm_repository_class_obj = ATMRepository()
    atm_repository_class_obj.saveATM(atm_class_obj1)
    atm_repository_class_obj.saveATM(atm_class_obj1)

    # atm machine object to perform operations, this will interact with the atm repository to get the atm details and perform operations accordingly
    atm_machine_class_obj1 = ATMMachine("ATM2", atm_repository_class_obj)
    atm_machine_class_obj1.insertCard(card_class_obj)
    atm_machine_class_obj1.enterPin("1234")
    atm_machine_class_obj1.selectOption("WITHDRAW")
    atm_machine_class_obj1.dispenseCash(600)



Demo()
















    