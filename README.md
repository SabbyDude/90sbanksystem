# DoofInc 80s/Retro Bank

## How to Run

1. Open the terminal in this directory either by:
   * Right clicking in the directory and choosing 'Open in Terminal' or,
   * Going to the address bar and typing 'cmd' and press Return key
2. Type 'pip install -r requirements.txt' in the terminal
3. Wait for all the libraries to install, (or install them manually, one by one)
4. Run mock.py to import existing mock data (Optional)
5. Close the terminal.
6. Run the 'run_bank.bat' file

## Save/Load Data

1. The App creates three 'pickle' files, bank_data, employee_data, and location_data to save/load those data
2. You can use 'mock.py' using 'python mock.py' to import mock data for customers, employee and locations to get started faster

## Working of Customer/Employee/Admin

1. Customer can create a bank account as well as log in into an existing account
2. Employee can only log in to an existing account, they can be created as the user
3. To log in as admin use 'admin' as username and 'password' as password

## Features of the bank:

1. For every user:

   * Change username and password
   * View their details
   * Log in and Log out
   * Save info

2. Customer:

   * Create account
   * Withdraw or Deposit Money
   * Transfer to another existing account
   * Show transaction history
   * Export statements
   * Specific 'Type of Account' Benefits

3. Employee:

   * Show customer list
   * Show analysis of the bank
   
4. Admin:

   * Add employee
   * remove employee
   * Remove employee
   * Add city
   * Add branch

## Features to add:

1. Saving benefiarcires
2. A way to remove customer account
