# Create tests that verify:

# - Depositing increases the balance

# - Withdrawing decreases the balance

# - Withdrawing too much raises ValueError

import pytest
import sys

from bank_account import BankAccount
@pytest.fixture

def bankAccount():
    return BankAccount()

@pytest.mark.skip(reason="This test is not ready yet")
def test_transfer():
    assert "blah"

@pytest.mark.skipif(sys.platform == "win", reason="won't run on windows")
def test_deposit(bankAccount): 
    bankAccount.deposit(10)
    assert bankAccount.balance == 10

def test_withdraw(bankAccount):
    bankAccount.deposit(10)
    bankAccount.withdraw(5)
    assert bankAccount.balance == 5


