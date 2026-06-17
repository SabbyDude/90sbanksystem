import pickle
from datetime import datetime
from BankClass import Bank, Customer, Employee 

# --- 1. LOCATION SEEDING ---
Bank.LOCATIONS = {
    "Aethelgard": {"id": 1001, "branches": [[50001, "Onyx Gate"], [50002, "Steam Quarter"], [50003, "Ashfalls"], [50004, "The Deep"]]},
    "Veridia Prime": {"id": 1002, "branches": [[50005, "Nexus Point"], [50006, "Aether Bridge"], [50007, "Green Canopy"], [50008, "The Vats"]]},
    "Shiroi Nami": {"id": 1003, "branches": [[50009, "Tidal Flats"], [50010, "Coral Tower"], [50011, "The Buoy"], [50012, "White Sand Port"]]},
    "Cinderpeak": {"id": 1004, "branches": [[50013, "Smelter Row"], [50014, "Pipe Dreams"], [50015, "The Filter"], [50016, "Black Hill"]]},
    "New Alexandria-by-the-Stars": {"id": 1005, "branches": [[50017, "Great Archive"], [50018, "Sun Dome"], [50019, "Central Core"], [50020, "Deep Level 9"]]},
    "The Whispering Spire": {"id": 1006, "branches": [[50021, "Apex Hub"], [50022, "Wind Vane"], [50023, "Layer 80"], [50024, "Atmosphere Deck"]]},
    "Zanibar Landing": {"id": 1007, "branches": [[50025, "Sludge Port"], [50026, "Rumble Alley"], [50027, "Market Delta"], [50028, "The Docks"]]},
    "Port Echo": {"id": 1008, "branches": [[50029, "Grotto Mouth"], [50030, "Silent Steps"], [50031, "Echo Chamber"], [50032, "Cliffside"]]},
    "Arboria Magna": {"id": 1009, "branches": [[50033, "Root Hollow"], [50034, "Bark Plaza"], [50035, "The Nursery"], [50036, "Leaf Dome"]]},
    "The Clockwork Bazaar": {"id": 1010, "branches": [[50037, "Gear District"], [50038, "Cog Wheel"], [50039, "The Ticking Market"], [50040, "Time Keeper Tower"]]}
}

# --- 2. CUSTOMER SEEDING ---
cust_list = [
    Customer("10085003013179", "Danny Phantom", 8395056658, "danny@mail.com", "Port Echo", "Silent Steps", "Regular", 43800.0, [
        ["29/12/2025 10:00", "Self", "Credit", 40000.0, "Opening Balance"],
        ["30/12/2025 12:00", "Self", "Credit", 10000.0, "Salary Deposit"],
        ["31/12/2025 09:00", "Investment", "Debit", 5000.0, "PPF Contribution"],
        ["31/12/2025 09:15", "Investment", "Debit", 1200.0, "Govt Savings Cert"]
    ], {"PPF": 5000.0, "Govt Cert": 1200.0}, "danny", "Danny1"),

    Customer("10015000122334", "SabbyDoof", 9876543210, "doof@mail.com", "Aethelgard", "Onyx Gate", "Savings", 132500.0, [
        ["25/12/2025 09:00", "Self", "Credit", 300000.0, "Opening Balance"],
        ["30/12/2025 15:30", "10055001877665", "Credit", 15000.0, "Consulting Fee"],
        ["31/12/2025 10:00", "Investment", "Debit", 140000.0, "10g 24K Gold"],
        ["31/12/2025 11:00", "Investment", "Debit", 37500.0, "15 Units Oscorp Stocks"],
        ["31/12/2025 12:00", "10055001877665", "Debit", 5000.0, "Holiday Gift"]
    ], {"Gold (grams)": 10.0, "Stocks (Oscorp)": 15}, "sabbydude", "sabbysabby"),

    Customer("10055001877665", "Tony Stark", 2125550100, "tony@starkindustries.com", "New Alexandria-by-the-Stars", "Sun Dome", "Savings", 24990000.0, [
        ["01/01/2008 08:00", "Self", "Credit", 100000000.0, "Opening Balance"],
        ["01/05/2008 08:00", "Self", "Credit", 5000000.0, "Arc Reactor Patent"],
        ["02/05/2008 10:00", "Investment", "Debit", 25000000.0, "5000 Units Stark Ind. Stocks"],
        ["02/05/2008 11:00", "Investment", "Debit", 50000000.0, "Stark Tower Acquisition"],
        ["02/05/2008 12:00", "Investment", "Debit", 5000000.0, "500 Govt Bonds"],
        ["30/12/2025 15:30", "10015000122334", "Debit", 15000.0, "Consulting Fee"],
        ["31/12/2025 12:00", "10015000122334", "Credit", 5000.0, "Holiday Gift"]
    ], {"Stocks (Stark Industries)": 5000, "Properties": ["Stark Tower"], "Bonds": 500}, "ironman", "Jarvis123"),

    Customer("10015000188900", "Arthur Morgan", 1899189918, "outlaw@blackwater.com", "Aethelgard", "Onyx Gate", "Regular", 300.0, [
        ["01/05/1899 06:00", "Self", "Credit", 100.0, "Opening Balance"],
        ["14/05/1899 18:30", "Self", "Credit", 500.0, "Stagecoach Heist"],
        ["15/05/1899 08:00", "Investment", "Debit", 200.0, "NPS Contribution"],
        ["16/05/1899 10:00", "10075002533221", "Debit", 100.0, "Old Debt Payment"]
    ], {"NPS": 200.0}, "cowboy", "Tahiti123"),

    Customer("10025000512345", "Geralt of Rivia", 1234123412, "butcher@blaviken.com", "Veridia Prime", "Nexus Point", "Savings", 111500.0, [
        ["10/08/1272 10:00", "Self", "Credit", 800000.0, "Opening Balance"],
        ["21/10/1272 12:00", "Self", "Credit", 1500.0, "Griffin Contract"],
        ["22/10/1272 09:00", "Investment", "Debit", 700000.0, "50g Gold"],
        ["23/10/1272 15:00", "10035000955443", "Credit", 10000.0, "Security Guarding Fee"]
    ], {"Gold (grams)": 50.0}, "witcher", "TossACoin1"),

    Customer("10045001399887", "Kratos", 9999999999, "ghost@sparta.com", "Cinderpeak", "Smelter Row", "Regular", 1500.0, [
        ["12/03/2005 09:00", "Self", "Credit", 1000.0, "Opening Balance"],
        ["13/03/2005 10:00", "Self", "Credit", 1000.0, "Hydra Reward"],
        ["14/03/2005 07:00", "Investment", "Debit", 500.0, "Life Insurance"]
    ], {"Insurance": 500.0}, "godofwar", "Boy123"),

    Customer("10085003022222", "Walter White", 5051234567, "heisenberg@mail.com", "Port Echo", "Silent Steps", "Current", 86000.0, [
        ["20/01/2008 10:00", "Self", "Credit", 7000.0, "Opening Balance"],
        ["30/01/2008 09:00", "Self", "Credit", 730000.0, "Product Distribution"],
        ["31/01/2008 10:00", "Investment", "Debit", 500000.0, "Fixed Deposit (Principal)"],
        ["31/01/2008 11:00", "Investment", "Debit", 150000.0, "Mutual Funds"],
        ["31/12/2025 14:00", "10095003311111", "Debit", 1000.0, "Legal Retainer"]
    ], {"FD": 621112.50, "Mutual Funds": 150000.0}, "heisenberg", "SayMyName1"),

    Customer("10095003311111", "Saul Goodman", 5055034455, "jimmy@mail.com", "Arboria Magna", "Root Hollow", "Current", 6000.0, [
        ["08/02/2015 09:00", "Self", "Credit", 6000.0, "Opening Balance"],
        ["09/02/2015 10:00", "Investment", "Debit", 2000.0, "LHP Mutual Funds"],
        ["31/12/2025 14:00", "10085003022222", "Credit", 1000.0, "Legal Retainer"],
        ["31/12/2025 15:00", "10025000599002", "Credit", 1000.0, "Referral Bonus"]
    ], {"Mutual Funds": 2000.0}, "slippin_jimmy", "ItsAllGoodMan1"),

    Customer("10055001712121", "Peter Parker", 2125550199, "spidey@dailybugle.com", "New Alexandria-by-the-Stars", "Great Archive", "Current", 5200.0, [
        ["10/08/2025 09:00", "Self", "Credit", 2000.0, "Opening Balance"],
        ["15/08/2025 10:00", "Self", "Credit", 4500.0, "Daily Bugle Payout"],
        ["20/08/2025 14:00", "Investment", "Debit", 800.0, "Mutual Fund Purchase"],
        ["25/08/2025 09:00", "Investment", "Debit", 500.0, "Mutual Fund Top-up"]
    ], {"Mutual Funds": 1300.0}, "webhead", "UncleBen1"),

    Customer("10035000955443", "Lara Croft", 4477009001, "explorer@croftmanor.com", "Shiroi Nami", "Tidal Flats", "Savings", 190000.0, [
        ["25/10/1996 14:00", "Self", "Credit", 8000000.0, "Opening Balance"],
        ["26/10/1996 10:00", "Investment", "Debit", 2800000.0, "200g Gold"],
        ["26/10/1996 12:00", "Investment", "Debit", 5000000.0, "Manor Plot"],
        ["23/10/1272 15:00", "10025000512345", "Debit", 10000.0, "Security Guarding Fee"]
    ], {"Gold (grams)": 200.0, "Properties": ["Croft Manor"]}, "tombraider", "Artifact7"),

    Customer("10105003788888", "Dustin Henderson", 3175550141, "dustin@hawkins.edu", "The Clockwork Bazaar", "Gear District", "Regular", 50.0, [
        ["15/07/1983 15:00", "Self", "Credit", 100.0, "Opening Balance"],
        ["16/07/1983 09:00", "Investment", "Debit", 50.0, "Post Office RD"]
    ], {"Post Office RD": 50.0}, "neverendingstory", "SuziePoo1"),

    Customer("10065002144332", "Ahsoka Tano", 1138113811, "snips@rebelalliance.com", "The Whispering Spire", "Apex Hub", "Savings", 20000.0, [
        ["25/05/1977 10:00", "Self", "Credit", 120000.0, "Opening Balance"],
        ["26/05/1977 11:00", "Investment", "Debit", 100000.0, "10 Tyrell Bonds"]
    ], {"Bonds": 10}, "fulcrum", "Skyguy1"),

    Customer("10025000599002", "Kim Wexler", 5055550122, "kim@hhm.law", "Veridia Prime", "Nexus Point", "Savings", 14000.0, [
        ["30/12/2025 18:00", "Self", "Credit", 65000.0, "Opening Balance"],
        ["31/12/2025 09:00", "Investment", "Debit", 50000.0, "Wayne Bonds"],
        ["31/12/2025 15:00", "10095003311111", "Debit", 1000.0, "Referral Bonus"]
    ], {"Bonds": 5}, "kim_wex", "ProBono123"),

    Customer("10075002533221", "Din Djarin", 5059998888, "mando@bounty.org", "Zanibar Landing", "Sludge Port", "Regular", 36860.0, [
        ["30/12/2025 18:00", "Self", "Credit", 200000.0, "Opening Balance"],
        ["31/12/2025 20:00", "Investment", "Debit", 163240.0, "NSC Investment"],
        ["16/05/1899 10:00", "10015000188900", "Credit", 100.0, "Old Debt Payment"]
    ], {"NSC": 163240.0}, "mando", "ThisIsTheWay")
]

# --- 3. EMPLOYEE SEEDING ---
emp_list = [
    Employee("Asian Paints", 9000000001, "service@asianpaints.com", "Lead Decorator", datetime(2000, 1, 1), 75000.0, "DecAsi20000101", "Paints@123"),
    Employee("Gordon Freeman", 9000000002, "g.freeman@blackmesa.com", "Physicist", datetime(1998, 11, 19), 85000.0, "PhyGor19981119", "Crowbar1"),
    Employee("Sarah Connor", 9000000003, "no_fate@resistance.com", "Security Chief", datetime(1984, 10, 26), 90000.0, "SecSar19841026", "T800terminator"),
    Employee("Robert Robertson III", 9000000004, "mechaman@sdn.com", "Dispatcher", datetime(2023, 5, 12), 55000.0, "MechaManRR3", "C0urtney"),
    Employee("Obi-Wan Kenobi", 9000000005, "ben@highground.com", "HR Manager", datetime(1977, 5, 25), 120000.0, "HR_Obi19770525", "HelloThere1"),
    Employee("Mike Ehrmantraut", 9000000006, "mike@lospollos.com", "Loss Prevention", datetime(2009, 3, 8), 95000.0, "LosMik20090308", "NoHalfMeasures")
]

# --- 4. AUDITOR & SAVING ---

print("--- STARTING LEDGER AUDIT ---")
all_good = True
for c in cust_list:
    t_list = next((val for val in vars(c).values() if isinstance(val, list)), None)
    if t_list is None:
        all_good = False
        continue
    calc_bal = 0
    for tx in t_list:
        if tx[2] == "Credit": calc_bal += tx[3]
        else: calc_bal -= tx[3]
    if abs(calc_bal - c.balance) > 0.01:
        print(f"FAILED: {c.name}'s balance ({c.balance}) doesn't match transactions ({calc_bal})!")
        all_good = False

if all_good:
    print("SUCCESS: All customer balances match histories.")
    # Saving Customer Data
    with open('bank_data.pkl', 'wb') as f: 
        pickle.dump(cust_list, f)
    # Saving Employee Data
    with open('employee_data.pkl', 'wb') as f: 
        pickle.dump(emp_list, f)
    # Saving Location Data
    with open('location_data.pkl', 'wb') as f: 
        pickle.dump(Bank.LOCATIONS, f)
    
    print(f"Saved {len(cust_list)} customers, {len(emp_list)} employees, and {len(Bank.LOCATIONS)} cities.")

print("--- AUDIT COMPLETE ---")