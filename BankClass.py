from datetime import datetime
import pickle
import sys
import random
import getpass
import loadingscreen

class Bank:
    LOCATIONS = {}

    def __init__(self, usnm, pswd):
        self.usnm = usnm
        self.pswd = pswd
    
    def change_password(self):
        oldp = getpass.getpass("Please enter your old password: ")
        if oldp == self.pswd:
            newp = getpass.getpass("Plese enter new password: ")
            if any(char.isupper() for char in newp) and any(char.islower() for char in newp) and any(char.isdigit() for char in newp) and len(newp) >= 8:
                newa = getpass.getpass("Please re-enter new password: ")
                if newp == newa:
                    self.pswd = newp
                    return "Password changed successfully!"
                else:
                    return "Passwords do not match"
            else:
                return "New password do not meet the specfied requirement!"
        else:
            return "Please enter the correct old password!"
    
    def forgot_password(self):
        chun = input("Enter your username to verify: ")
        if chun == self.usnm:
            newp = getpass.getpass("Plese enter new password: ")
            if any(char.isupper() for char in newp) and any(char.islower() for char in newp) and any(char.isdigit() for char in newp) and len(newp) >= 8:
                newa = getpass.getpass("Please re-enter new password: ")
                if newp == newa:
                    self.pswd = newp
                    return "Password changed successfully!"
                else:
                    return "Passwords do not match"
            else:
                return "New password do not meet the specfied requirement!"
        else:
            return "Incorrect username or user does not exist"        

    def change_username(self):
        chun = input("Enter your username to verify: ")
        chpd = getpass.getpass("Enter your password to verify: ")
        if chun == self.usnm and chpd == self.pswd:
            newu = input("Enter your new username: ")
            self.usnm = newu
            return "\nUsername changed successfully"
        else:
            return f"\nIncorrect username or password!"


class Customer(Bank):
    def __init__(self, accnum, name, phone, email, city, branch, toa, balance, tnhr, benefits, usnm, pswd):
        super().__init__(usnm, pswd)
        self.accnum = accnum
        self.name = name
        self.phone = phone
        self.email = email
        self.city = city
        self.branch = branch
        self.toa = toa
        self.balance = balance
        self.tnhr = tnhr
        self.benefits = benefits if benefits is not None else {}
    
    def credit(self, amount, purpose, note="Self"):
        self.balance += amount
        now = datetime.now().strftime("%d/%m/%Y %H:%M")
        tt = [now, note, "Credit", amount, purpose]
        self.tnhr.append(tt)
        return f"\nYour account {self.accnum} was successfully credited with Rs.{amount} for {purpose}, your current balance is Rs.{self.balance}"
    
    def debit(self, amount, purpose, note="Self"):
        if amount > self.balance:
            sda = amount - self.balance
            return f"\nYou only have Rs.{self.balance} in your account {self.accnum}. You cannot withdraw {amount}, add {sda} more"
        else:
            nbl = self.balance - amount
            if self.toa == "Current" and nbl < 2000:
                return f"\nYour available balance limit is Rs.2000, debiting {amount} would exhaust that!"
            elif self.toa == "Savings" and nbl < 10000:
                return f"\nYour available balance limit is Rs.10000, debiting {amount} would exhaust that!"
            else:
                self.balance -= amount
                now = datetime.now().strftime("%d/%m/%Y %H:%M")
                tt = [now, note, "Debit", amount, purpose]
                self.tnhr.append(tt)
                return f"\nYour account {self.accnum} was successfully debited with Rs.{amount} for {purpose}, your current balance is Rs.{self.balance}"

    def showdet(self, username, password):
        if self.usnm == username and self.pswd == password:
            profile = f"\n" + "="*80 + f"\n[ CUSTOMER PROFILE : {self.name.upper()} ]\n" + "-"*80
            profile += f"\nAccount Number : {self.accnum:<20} Account Type : {self.toa}"
            profile += f"\nCurrent Balance: Rs.{self.balance:,.2f}"
            profile += f"\nBranch         : {self.branch:<20} City         : {self.city}"
            profile += f"\nContact        : +91 {self.phone:<16} Email        : {self.email}"
            profile += f"\n" + "-"*80 + "\n[ ASSET PORTFOLIO ]\n"
            if not self.benefits:
                profile += "No active investments found."
            else:
                for asset, val in self.benefits.items():
                    profile += f"{asset:<20} : {val}\n"
            profile += "\n" + "="*80
            return profile
        else:
            return f"\nIncorrect username or password or customer does not exist!"
    
    def showtnhr(self):        
        print(f"\n{'Date':<18} {'Reference':<16} {'Type':<10} {'Amount':<12} {'Purpose':<20}")
        print("-" * 80)
        for i in self.tnhr:
            print(f"{i[0]:<18} {str(i[1]):<16} {i[2]:<10} {i[3]:>10,.2f}   {i[4]:<20}")

    def export_statement(self):
        filename = f"{self.accnum}_statement.txt"
        with open(filename, "w") as f:
            f.write(f"SabbyDoof {self.toa} Bank Statement\nAccount Holder: {self.name}\n")
            f.write("-" * 80 + "\n")
            f.write(f"{'Date':<18} {'Reference':<16} {'Type':<10} {'Amount':<12} {'Purpose':<20}\n")
            for i in self.tnhr:
                f.write(f"{i[0]:<18} {str(i[1]):<16} {i[2]:<10} {i[3]:>10,.2f}   {i[4]:<20}\n")
            f.write("-" * 80 + "\n")
            f.write(f"Current Balance: Rs.{self.balance:,.2f}\n")
        return f"Statement exported to {filename}"
    def invest_menu(self):
        print("\n" + "="*40 + "\n   INVESTMENT OPTIONS\n" + "-"*40)
        
        if self.toa == "Savings":
            print("1. Buy Gold")
            print("2. Real Estate")
            print("3. Stocks")
            print("4. Bonds")
            ich = int(input("\nSelect Asset: "))
            
            if ich == 1:
                w_opts = {1: 1, 2: 5, 3: 10, 4: 11.66}
                p_opts = {1: 0.75, 2: 0.916, 3: 1.0}
                print("\nWeights:")
                print("1. 1g\n2. 5g\n3. 10g\n4. 11.66g")
                w_idx = int(input("Choose Weight: "))
                w = w_opts.get(w_idx, 0)
                print("\nPurity:")
                print("1. 18K\n2. 22K\n3. 24K")
                p_idx = int(input("Choose Purity: "))
                p = p_opts.get(p_idx, 0)
                
                cost = (w * p) * 14000
                print(f"\nPROMPT: Rs.{cost:,.2f} will be deducted from your account.")
                if input("Confirm purchase? (yes/no): ").lower() != 'yes': return
                
                res = self.debit(cost, f"Gold {w}g", note="Investment")
                print(res)
                if "successfully" in res:
                    self.benefits['Gold (grams)'] = self.benefits.get('Gold (grams)', 0) + w

            elif ich == 2:
                props = {1: ["Plot", 1000000], 2: ["Villa", 5000000], 3: ["Penthouse", 12000000]}
                print("\nReal Estate Options:")
                print("1. Plot (10L)\n2. Villa (50L)\n3. Penthouse (1.2Cr)")
                p_idx = int(input("Choose Property: "))
                p_cho = props.get(p_idx)
                
                cost = p_cho[1]
                print(f"\nPROMPT: Rs.{cost:,.2f} will be deducted from your account.")
                if input("Confirm purchase? (yes/no): ").lower() != 'yes': return
                
                res = self.debit(cost, p_cho[0], note="Investment")
                print(res)
                if "successfully" in res:
                    self.benefits['Properties'] = self.benefits.get('Properties', []) + [p_cho[0]]

            elif ich == 3:
                stocks = {
                    1: ["Stark Industries", 4500], 2: ["Wayne Enterprises", 4200],
                    3: ["Cyberdyne Systems", 3800], 4: ["Oscorp", 3100],
                    5: ["Tyrell Corp", 5200], 6: ["Weyland-Yutani", 4700],
                    7: ["Aperture Science", 2900], 8: ["Umbrella Corp", 1500],
                    9: ["Gringotts Bank", 6000], 10: ["ACME Corp", 1200]
                }
                print("\nAvailable Stocks:")
                for k, v in stocks.items():
                    print(f"{k}. {v[0]:<20} | Price: Rs.{v[1]:,.2f}")
                
                s_idx = int(input("\nSelect Stock: "))
                qty = int(input("Units to buy: "))
                cost = stocks[s_idx][1] * qty
                
                print(f"\nPROMPT: Rs.{cost:,.2f} will be deducted from your account.")
                if input("Confirm purchase? (yes/no): ").lower() != 'yes': return
                
                res = self.debit(cost, f"{qty} {stocks[s_idx][0]}", note="Investment")
                print(res)
                if "successfully" in res:
                    label = f"Stocks ({stocks[s_idx][0]})"
                    self.benefits[label] = self.benefits.get(label, 0) + qty

            elif ich == 4:
                price = 10000
                qty = int(input("Units of Bonds: "))
                cost = qty * price
                print(f"\nPROMPT: Rs.{cost:,.2f} will be deducted from your account.")
                if input("Confirm purchase? (yes/no): ").lower() != 'yes': return
                
                res = self.debit(cost, f"{qty} Bonds", note="Investment")
                print(res)
                if "successfully" in res:
                    self.benefits['Bonds'] = self.benefits.get('Bonds', 0) + qty

        elif self.toa == "Current":
            print("1. Fixed Deposit\n2. Mutual Funds")
            ich = int(input("Select: "))
            if ich == 1:
                amt = float(input("Amount: "))
                print("\nTenure Options:")
                print("1. 1yr (6.5%)\n2. 3yr (7.5%)\n3. 5yr (8.5%)")
                t_cho = int(input("Choice: "))
                
                rates = {1: 0.065, 2: 0.075, 3: 0.085}
                years = {1: 1, 2: 3, 3: 5}
                
                if t_cho in rates:
                    r = rates[t_cho]
                    t = years[t_cho]
                    maturity_amt = amt * ((1 + r) ** t)
                    
                    print(f"\nAfter {t} years at {r*100}% of Rs.{amt:,.2f}, you will receive Rs.{maturity_amt:,.2f}.")
                    print(f"PROMPT: Rs.{amt:,.2f} will be deducted from your account.")
                    
                    if input("Confirm deposit? (yes/no): ").lower() != 'yes': return
                    
                    res = self.debit(amt, f"FD ({t}yr @ {r*100}%)", note="Investment")
                    print(res)
                    if "successfully" in res:
                        self.benefits['FD'] = self.benefits.get('FD', 0) + maturity_amt
                else:
                    print("Invalid Choice!")
            elif ich == 2:
                amt = float(input("Amount to invest: "))
                print(f"\nPROMPT: Rs.{amt:,.2f} will be deducted from your account.")
                if input("Confirm investment? (yes/no): ").lower() != 'yes': return
                
                res = self.debit(amt, "Mutual Fund", note="Investment")
                print(res)
                if "successfully" in res:
                    self.benefits['Mutual Funds'] = self.benefits.get('Mutual Funds', 0) + amt

        elif self.toa == "Regular":
            print("1. PPF\n2. ETF\n3. NPS")
            ich = int(input("Select: "))
            names = {1: "PPF", 2: "ETF", 3: "NPS"}
            amt = float(input(f"Contribution for {names[ich]}: "))
            
            print(f"\nPROMPT: Rs.{amt:,.2f} will be deducted from your account.")
            if input("Confirm contribution? (yes/no): ").lower() != 'yes': return
            
            res = self.debit(amt, names[ich], note="Investment")
            print(res)
            if "successfully" in res:
                self.benefits[names[ich]] = self.benefits.get(names[ich], 0) + amt

class Employee(Bank):
    def __init__(self, name, phone, email, job, doj, salary, usnm, pswd):
        super().__init__(usnm, pswd)
        self.name = name
        self.phone = phone
        self.email = email
        self.job = job
        self.doj = doj
        self.salary = salary
    
    def showdet(self, username, password):
        if self.usnm == username and self.pswd == password:
            adate = f"{(self.doj).strftime('%d')}/{(self.doj).strftime('%m')}/{(self.doj).year}"
            profile = f"\n" + "="*80 + f"\n[ EMPLOYEE PROFILE : {self.name.upper()} ]\n" + "-"*80
            profile += "\n"
            profile += f"\nRole : {self.job} \tJoining Date : {adate}"
            profile += f"\nSalary: Rs.{self.salary:,.2f}"
            profile += f"\nContact        : +91 {self.phone:<16} Email        : {self.email}"
            profile += "\n" + "="*80
            return profile
        else:
            return "\nUnable to process your request. Try again later.\n"

    def custdata(self, customers):
        print("------------------------------")
        for i in customers:  
            creation_date = i.tnhr[0][0]
            print(f"Account Number    : {i.accnum.strip()}")
            print(f"Name              : {i.name}")
            print(f"Customer Since    : {creation_date}") 
            print(f"Current Balance   : Rs.{i.balance:,.2f}")
            print(f"Account Type      : {i.toa}")
            print(f"Contact           : {i.phone} | {i.email}")
            print(f"Home Branch       : {i.branch} ({i.city})")
            print("-" * 40)
        print(f"Total Database Records: {len(customers)}")
        print("="*40)
    
    def show_analytics(self, cust_list):
        def total_holdings():
            total_cash = sum(c.balance for c in cust_list)
            avg_bal = total_cash / len(cust_list) if cust_list else 0
            print("\n" + "═"*40)
            print(f"{'BANK LIQUIDITY REPORT':^40}")
            print("═"*40)
            print(f"Total Cash in Vault : {total_cash:>15,.2f}")
            # ,.2f}
            print(f"Average Account Bal : {avg_bal:>15,.2f}")
            print("═"*40)

        def wealth_distribution():
            total_customers = len(cust_list)
            # Create a dictionary to hold both Count and Total Balance per type
            stats = {
                "Savings": {"count": 0, "wealth": 0.0},
                "Current": {"count": 0, "wealth": 0.0},
                "Regular": {"count": 0, "wealth": 0.0}
            }
            
            # Populate the data in a single pass for efficiency
            for c in cust_list:
                if c.toa in stats:
                    stats[c.toa]["count"] += 1
                    stats[c.toa]["wealth"] += c.balance

            print("\n" + "═"*75)
            print(f"{'MARKET SHARE & WEALTH DISTRIBUTION':^75}")
            print("═"*75)
            print(f"{'Acc Type':<10} | {'Visual Share':<20} | {'Qty':<5} | {'Total Wealth':<20}")
            print("-" * 75)

            for toa, data in stats.items():
                count = data["count"]
                wealth = data["wealth"]
                
                # Visual bar based on account count
                bar_len = int((count / total_customers) * 20) if total_customers > 0 else 0
                bar = "█" * bar_len
                
                # Format: Type | Bar | Count | Formatted Wealth
                print(f"{toa:<10} | {bar:<20} | {count:03} | Rs.{wealth:>15,.2f}")
            
            print("═"*75)

        def sort_and_show_hni():
            print("\n" + "═"*40)
            print(f"{'TOP 5 HIGH NET-WORTH INDIVIDUALS':^40}")
            print("═"*40)
            top_5 = sorted(cust_list, key=lambda x: x.balance, reverse=True)[:5]
            for i, cust in enumerate(top_5, 1):
                print(f"{i}. {cust.name:<20} | {cust.balance:>12,.2f}")
            print("═"*40)
        
        def branch_performance_report():
            performance = {}
            for c in cust_list:
                key = (c.city, c.branch)
                if key not in performance:
                    performance[key] = {"count": 0, "wealth": 0.0}
                performance[key]["count"] += 1
                performance[key]["wealth"] += c.balance

            sorted_branches = sorted(performance.items(), key=lambda x: x[1]['wealth'], reverse=True)

            print("\n" + "═"*90)
            print(f"{'ACTIVE BRANCH PERFORMANCE & VALUE REPORT':^90}")
            print("═"*90)
            print(f"{'City':<30} | {'Branch':<20} | {'Users':<6} | {'Total Value'}")
            print("-" * 90)

            for (city, branch), data in sorted_branches:
                print(f"{city:<30} | {branch:<20} | {data['count']:^6} | Rs.{data['wealth']:>18,.2f}")

            print("═"*90)
            if sorted_branches:
                top = sorted_branches[0]
                print(f"MVP BRANCH: {top[0][1]} ({top[0][0]}) with Rs.{top[1]['wealth']:,.2f}")
            print("═"*90)

        while True:
            print("\n--- EMPLOYEE ANALYTICS PANEL ---")
            print("1. Total Bank Holdings")
            print("2. Wealth Distribution (Chart)")
            print("3. Rank HNI Customers (Top 5)")
            print("4. Show Branch Performance")
            print("5. Back to Employee Menu")

            choice = input("Select report type: ")

            if choice == '1':
                total_holdings()
            elif choice == '2':
                wealth_distribution()
            elif choice == '3':
                sort_and_show_hni()
            elif choice == '5':
                break
            elif choice == '4':
                branch_performance_report()
            else:
                print("Invalid Choice!")
 
class Admin(Bank):
    def __init__(self, usnm, pswd):
        super().__init__(usnm, pswd)
    
    def showemp(self, memployees):
        print("\n" + "="*71)
        print(f"{'No.':<4} {'Name':<20} {'Role':<15} {'Salary':<15} {'Joining Date':<15}")
        print("-" * 71)
        for i, emp in enumerate(memployees):
            adate = emp.doj.strftime('%d/%m/%Y')
            print(f"{i+1:<4} {emp.name:<20} {emp.job:<15} {emp.salary:<15,.2f} {adate:<15}")
        print("-" * 71)
        print(f"Total Employees: {len(memployees)}")
        print("="*71)

    def addemp(self):
        name = input("Enter the employees' name: ")
        phone = int(input("Enter the employees' phone number: "))
        email = input("Enter the employees' email: ")
        job = input("Enter the employees' role: ")
        dateobj = input("Enter the employees' date of joining as DD/MM/YYYY: ")
        doj = datetime.strptime(dateobj, "%d/%m/%Y")
        salary = float(input("Enter the employees' salary: "))
        usnm = f"{job[0:3]}{name[0:3]}{doj.year}{doj.strftime('%m')}{doj.strftime('%d')}"
        pswd = f"{doj.year}{doj.month}{doj.day}{random.randrange(10001, 99001)}"
        print(f"\nSUCCESS: Employee account created.\nUsername: {usnm}\nPassword: {pswd}\n")
        data_employee = [name, phone, email, job, doj, salary, usnm, pswd]
        return Employee(*data_employee)

    def rememp(self, memployees):
        delnam = input("\nEnter Name of employee you are removing: ")
        delmal = input("\nEnter Mail of employee you are removing: ")
        found = False
        for i in memployees:
            if delnam in i.name and delmal in i.email:
                found = True
                print(f"\nName: {delnam}\tEmail: {delmal}\tUsername: {i.usnm}\n")
                sho = input("Is this the employee that should be removed? [Y/n]: ")
                if (sho == 'Y' or sho == 'y'):
                    memployees.remove(i)
                    return "Employee removed successfully"
                else:
                    return "\nEmployee still in the system!\n"
        if found == False:
            return f"\nEmployee doesn't exist\n"
        
    def remove_customer(self, customers):
        acc_to_del = input("Enter Account Number to delete: ")
        for c in customers:
            if c.accnum == acc_to_del:
                confirm = input(f"Are you sure you want to delete {c.name}'s account? (y/n): ")
                if confirm.lower() == 'y':
                    name = c.name
                    customers.remove(c)
                    return f"Account {acc_to_del} of {name} removed successfully!"
        return"Account not found."

    def generate_ids(self):
        all_city_ids = [data["id"] for data in Bank.LOCATIONS.values()]
        new_city_id = max(all_city_ids) + 1

        all_branch_ids = []
        for data in Bank.LOCATIONS.values():
            for b in data["branches"]:
                all_branch_ids.append(b[0])
        new_branch_id = max(all_branch_ids) + 1

        return new_city_id, new_branch_id
    
    def manage_locations(self):
        print("\n1. Add New City & Branch\n2. Add Branch to Existing City\n3. View All Cities and Branches")
        cho = input("Choice: ")

        if cho == '3':
            print("\n" + "═"*55)
            print(f"{'CITY':<30} | {'BRANCH':<20}")
            print("═"*55)
            # Sorting cities alphabetically like Excel
            for city in sorted(Bank.LOCATIONS.keys()):
                for branch_data in Bank.LOCATIONS[city]["branches"]:
                    # branch_data[1] is the name of the branch
                    print(f"{city:<30} | {branch_data[1]:<20}")
            print("═"*55)
            return

        new_city_id, new_branch_id = self.generate_ids()

        if cho == '1':
            city_name = input("Enter New City Name: ")
            branch_name = input("Enter First Branch Name: ")
            Bank.LOCATIONS[city_name] = {"id": new_city_id, "branches": [[new_branch_id, branch_name]]}
            print(f"Success! {city_name} added with branch {branch_name}")

        elif cho == '2':
            cities = sorted(list(Bank.LOCATIONS.keys()))
            for i, city in enumerate(cities, 1): print(f"{i}. {city}")
            try:
                c_idx = int(input("Select City: ")) - 1
                branch_name = input("Enter New Branch Name: ")
                Bank.LOCATIONS[cities[c_idx]]["branches"].append([new_branch_id, branch_name])
                print(f"Success! {branch_name} added to {cities[c_idx]}")
            except (ValueError, IndexError):
                print("Invalid selection.")

def pause():
    print("\n" + "─" * 80)
    input(" TRANSACTION COMPLETE. PRESS ENTER TO RETURN TO MENU... ")

def CreateAccount():
    def chooseCity():
        city_names = list(Bank.LOCATIONS.keys())
        print("\n")
        for i in range(len(city_names)):
            print(f"{i+1}: {city_names[i]}")
        choice = int(input("\nEnter number corresponding to your city: "))
        selected_name = city_names[choice-1]
        selected_id = Bank.LOCATIONS[selected_name]["id"]
        return [selected_id, selected_name]
    
    def chooseBranch(cityID):
        towns = []
        for city_info in Bank.LOCATIONS.values():
            if city_info["id"] == cityID:
                towns = city_info["branches"]
                break
        print("\n")
        for i in range(len(towns)):
            print(f"{i+1}: {towns[i][1]}")
        choice = int(input("\nEnter number corresponding to your branch: "))
        return towns[choice-1]

    def chooseToa():
        print("="*80)
        print(f"\n[ SAVINGS BANK ACCOUNT ]")
        print(f"Min Balance  : Rs. 10,000")
        print(f"Intended For : Corporates, Large Business Owners & Families")
        print(f"Benefits     : Gold, Real Estate, Stocks & Bonds.")
        print("-" * 80)
        print(f"\n[ CURRENT BANK ACCOUNT ]")
        print(f"Min Balance  : Rs. 2,000")
        print(f"Intended For : Salaried Professionals")
        print(f"Benefits     : Fixed Deposits and Mutual Funds.")
        print("-" * 80)
        print(f"\n[ REGULAR BANK ACCOUNT ]")
        print(f"Min Balance  : Rs. 0")
        print(f"Intended For : Students & Freelancers")
        print(f"Benefits     : PPF, ETF, and NPS.")
        print("="*80)
        
        toa = ["Savings", "Current", "Regular"]
        for i in range(len(toa)):
            print(f"\n{i+1}: {toa[i]}")
        choice = int(input("\nEnter number corresponding to your account type: "))
        choice-=1
        if 0 > choice or choice > 2:
            print("Invalid Choice!")
            return chooseToa()
        balance = float(input("Enter Opening Balance: "))
        if choice == 0 and balance < 10000:
            print("You need to need atleast Rs.10,000 in savings account!")
            return chooseToa()
        elif choice == 1 and balance < 2000:
            print("You need to need to atleast Rs.2,000 in your current account!")
            return chooseToa()
        else:
            print(f"\nRs.{balance:,.2f} successfully added to your {toa[choice]} account!")
            return [toa[choice], balance]

    def AccandPass(cityID, brnID):
        lastnum = str(random.randrange(12001, 89364))
        accnumb = f"{cityID}{brnID}{lastnum}"
        newp = getpass.getpass("Plese enter new password: ")
        if any(char.isupper() for char in newp) and any(char.islower() for char in newp) and any(char.isdigit() for char in newp) and len(newp) >= 8:
            newa = getpass.getpass("Please re-enter new password: ")
            if newp == newa:
                return [accnumb, newa]
            else:
                print("Passwords do not match")
        else:
            print("\nERROR: Password must have Uppercase, Lowercase, Digits, and more than 8 characters! Try again.")
            return AccandPass(cityID, brnID)
    
    name = input("Enter your full name: ")
    phone = int(input("Enter your phone number: "))
    email = input("Enter your email ID: ")
    citynum = chooseCity()
    city = citynum[1]
    branchcho = chooseBranch(citynum[0])
    branch = branchcho[1]
    taandbl = chooseToa()
    toa = taandbl[0]
    balance = taandbl[1]
    usnm = input("Enter your desrired username: ")
    gogain = AccandPass(citynum[0], branchcho[0])
    pswd = gogain[1]
    accnum = gogain[0]
    now = datetime.now().strftime("%d/%m/%Y %H:%M")
    tnhr = [[now, "Self", "Credit", balance, "Opening Balance"]]
    
    youracc = [accnum, name, phone, email, city, branch, toa, balance, tnhr, {}, usnm, pswd]
    print("Your account was created successfully")
    pause()
    return youracc

def mainmenu(customers, memployees, adminfile):

    def emp_menu(sing_emp):
        cho = 8
        print("\nLogin successful")
        while(cho > 0):
            loadingscreen.display_header(sing_emp.name, "emp")
            print(f"\t\t1. Show {sing_emp.name} details\t\t")
            print("\t\t2. Show Customers List\t\t")
            print("\t\t3. Change Username\t\t")
            print("\t\t4. Change Password\t\t")
            print("\t\t5. Show Reports\t\t")
            print("\t\t6. Logout\t\t")
            cho = int(input("\nChoose one of the above options: "))
            if cho == 1: 
                print(sing_emp.showdet(sing_emp.usnm, sing_emp.pswd))
                pause()
            elif cho == 2: 
                sing_emp.custdata(customers)
                pause()
            elif cho == 6:
                print("\nEmployee logout successfully")
                loadingscreen.logout_animation("Employee")
                break
            elif cho == 3: 
                print(sing_emp.change_username())
                pause()
            elif cho == 4: 
                print(sing_emp.change_password())
                pause()
            elif cho == 5: 
                sing_emp.show_analytics(customers)

    def adminmenu(oneadmin):
        print("\nLogin successful!\n")
        cho = 8
        while(cho > -1):
            loadingscreen.display_header("ADMINISTRATOR", "admin")
            print(f"Welcome Admin!")
            print("\t\t\t1. Add Employee")
            print("\t\t\t2. View Employee Details")
            print("\t\t\t3. Remove Employee")
            print("\t\t\t4. Remove Customer")
            print("\t\t\t5. Manage Location")
            print("\t\t\t0. Logout")
            cho = int(input("Enter your choice: "))
            if cho == 1:
                single_employee = oneadmin.addemp()
                memployees.append(single_employee)
                pause()
            elif cho == 2: 
                oneadmin.showemp(memployees)
                pause()
            elif cho == 3: 
                print(oneadmin.rememp(memployees))
                pause()
            elif cho == 0:
                print("\nAdmin Logout Successful! ")
                loadingscreen.logout_animation("Admin")
                break
            elif cho == 4:
                print(oneadmin.remove_customer(customers))
                pause()
            elif cho == 5:
                oneadmin.manage_locations()
                pause()

    def account_menu(customer):
        
        def transfer():
            acnm = input("\nEnter Account Number of the Reciever: ")
            found = False
            for i in customers:
                if i.accnum.strip() == acnm.strip():
                    found = True
                    yon = input(f"Account found! Is it {i.name}?: ")
                    if yon == 'Y' or yon == 'y':
                        amount = float(input("How much amount would you like to transfer? Rs. :"))
                        old_balance = customer.balance
                        purpose = input("Enter purpose of transfer: ")
                        if not purpose: purpose = "Funds Transfer"
                        print(customer.debit(amount, purpose, note=i.accnum))
                        if customer.balance < old_balance:
                            i.credit(amount, purpose, note=customer.accnum)
                            print(f"Transfer Successful! Rs.{amount} sent to {i.name}")
                        else: print("Transfer Failed: Sender balance was not updated.")
                    break
            if not found: print("\nAccount Not Found!")

        print("\nLogin successful!")
        cho = 11
        while(cho > 0):
            loadingscreen.display_header(customer.name, "customer")
            print(f"\n\nWelcome back {customer.name}\n\n")
            print("\t\t\t1. View Account Details\n\t\t\t2. Withdraw Money\n\t\t\t3. Deposit Money")
            print("\t\t\t4. Change Username\n\t\t\t5. Change Password\n\t\t\t6. Transfer to an Account")
            print("\t\t\t7. Showing Transaction History\n\t\t\t8. Export Account Statement")
            print("\t\t\t9. Investment Options\n\t\t\t0. Logout")
            cho = int(input("Enter your choice: "))
            if cho == 1: 
                print(customer.showdet(customer.usnm, customer.pswd))
                pause()
            elif cho == 2:
                money = float(input("How much you want to withdraw? Rs. :"))
                print(customer.debit(money, input("Purpose of withdrawal: ")))
                pause()
            elif cho == 3:
                money = float(input("How much you want to deposite? Rs. :"))
                print(customer.credit(money, input("Purpose of deposit: ")))
                pause()
            elif cho == 4: 
                print(customer.change_username())
                pause()
            elif cho == 5: 
                print(customer.change_password())
                pause()
            elif cho == 6: 
                transfer()
                pause()
            elif cho == 7: 
                customer.showtnhr()
                pause()
            elif cho == 8: 
                print(customer.export_statement())
                pause()
            elif cho == 9: 
                customer.invest_menu()
                pause()
            elif cho == 0:
                print("Customer Logout Successful!")  
                loadingscreen.logout_animation("Customer")
                break

    cho = 8
    while(cho > 0):
        loadingscreen.display_header(f"USER")
        print("\t\t\t\nWelcome to doofINC Bank\t\t\t\nMenu\n")
        print("1. Create a new Bank Account\n2. Log in into existing Bank Account\n3. Log in into employee Bank Account\n4. Log in into Admin's Portal\n5. Exit Bank")
        cho = int(input("\nChoose one of the above options: "))
        if cho == 1:
            customer_data = CreateAccount()
            customers.append(Customer(*customer_data))
        elif cho == 2:
            if not customers: print("\nPlease create an account first!")
            else:
                user = input("\nEnter Username: ")
                pasw = getpass.getpass("\nEnter Password: ")
                single_customer = next((c for c in customers if c.usnm == user and c.pswd == pasw), None)
                if single_customer:
                    loadingscreen.sync_animation("customer") 
                    account_menu(single_customer)
                    
                else: print("Customer not Found!")
        elif cho == 3:
            if not memployees: print("\nNo employees present!")
            else:
                user = input("\nEnter Username: ")
                pasw = getpass.getpass("\nEnter Password: ")
                sing_emp = next((c for c in memployees if c.usnm == user and c.pswd == pasw), None)
                if sing_emp: 
                    loadingscreen.sync_animation("emp")
                    emp_menu(sing_emp)
                else: print("\nEmployee not found!")
        elif cho == 4:
            user = input("\nEnter Username: ")
            pasw = getpass.getpass("\nEnter Password: ")
            if user == adminfile[0] and pasw == adminfile[1]: 
                loadingscreen.sync_animation("admin")
                adminmenu(Admin(adminfile[0], adminfile[1]))
            else: print("Incorrect Username or Password!")
        elif cho == 5:
            print("Thank you for using the bank!")
            pickle.dump(customers, open('bank_data.pkl', 'wb'))
            pickle.dump(memployees, open('employee_data.pkl', 'wb'))
            pickle.dump(Bank.LOCATIONS, open('location_data.pkl', 'wb'))
            loadingscreen.run_shutdown()
            sys.exit()

def main():

    try: customers = pickle.load(open('bank_data.pkl', 'rb')) 
    except: customers = []
    try: memployees = pickle.load(open('employee_data.pkl', 'rb')) 
    except: memployees = []
    try: Bank.LOCATIONS = pickle.load(open('location_data.pkl', 'rb'))
    except: pass
    adminfile = ["admin", "password"]

    mainmenu(customers, memployees, adminfile)

if __name__ == "__main__":
    main()