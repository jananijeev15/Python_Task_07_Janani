import csv
import os
from datetime import datetime

class Employee:
    """Employee class to represent an employee in the system"""
    
    def __init__(self, emp_id, name, department, designation, salary):
        """Constructor to initialize employee attributes"""
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.designation = designation
        self.salary = salary
    
    def __str__(self):
        """String representation of employee"""
        return f"{self.emp_id} | {self.name} | {self.department} | {self.designation} | {self.salary}"
    
    def update(self, department=None, designation=None, salary=None):
        """Update employee details"""
        if department:
            self.department = department
        if designation:
            self.designation = designation
        if salary:
            self.salary = salary


class EmployeeManagementSystem:
    """Employee Management System class to manage employee operations"""
    
    def __init__(self):
        """Initialize the system with empty employee list"""
        self.employees = []
        self.load_from_csv()
    
    def add_employee(self, emp_id, name, department, designation, salary):
        """Add a new employee to the system"""
        # Check if employee ID already exists
        if any(emp.emp_id == emp_id for emp in self.employees):
            print(f"❌ Error: Employee ID {emp_id} already exists!")
            return False
        
        try:
            salary = float(salary)
            employee = Employee(emp_id, name, department, designation, salary)
            self.employees.append(employee)
            print(f"✅ Employee '{name}' added successfully!")
            self.save_to_csv()
            return True
        except ValueError:
            print("❌ Error: Salary must be a valid number!")
            return False
    
    def view_all_employees(self):
        """Display all employees in tabular format"""
        if not self.employees:
            print("\n❌ No employees found in the system!")
            return
        
        print("\n" + "="*75)
        print(f"{'ID':<8} {'Name':<20} {'Department':<15} {'Designation':<15} {'Salary':<10}")
        print("="*75)
        
        for emp in self.employees:
            print(f"{emp.emp_id:<8} {emp.name:<20} {emp.department:<15} {emp.designation:<15} ₹{emp.salary:<9.2f}")
        
        print("="*75 + "\n")
    
    def search_employee(self, search_type, search_value):
        """Search employee by ID or Name"""
        found_employees = []
        
        if search_type.lower() == 'id':
            found_employees = [emp for emp in self.employees if emp.emp_id == int(search_value)]
        elif search_type.lower() == 'name':
            found_employees = [emp for emp in self.employees if emp.name.lower() == search_value.lower()]
        
        if found_employees:
            print("\n" + "="*75)
            print(f"{'ID':<8} {'Name':<20} {'Department':<15} {'Designation':<15} {'Salary':<10}")
            print("="*75)
            for emp in found_employees:
                print(f"{emp.emp_id:<8} {emp.name:<20} {emp.department:<15} {emp.designation:<15} ₹{emp.salary:<9.2f}")
            print("="*75 + "\n")
            return found_employees
        else:
            print(f"\n❌ Employee Not Found\n")
            return []
    
    def update_employee(self, emp_id):
        """Update employee details"""
        employee = next((emp for emp in self.employees if emp.emp_id == emp_id), None)
        
        if not employee:
            print(f"❌ Employee with ID {emp_id} not found!")
            return
        
        print(f"\n📋 Current Details of {employee.name}:")
        print(f"  Department: {employee.department}")
        print(f"  Designation: {employee.designation}")
        print(f"  Salary: ₹{employee.salary}")
        print("\nWhat would you like to update?")
        print("1. Department")
        print("2. Designation")
        print("3. Salary")
        print("4. All")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            new_dept = input("Enter new department: ")
            employee.update(department=new_dept)
            print(f"✅ Department updated to '{new_dept}'")
        elif choice == '2':
            new_desig = input("Enter new designation: ")
            employee.update(designation=new_desig)
            print(f"✅ Designation updated to '{new_desig}'")
        elif choice == '3':
            try:
                new_salary = float(input("Enter new salary: "))
                employee.update(salary=new_salary)
                print(f"✅ Salary updated to ₹{new_salary}")
            except ValueError:
                print("❌ Invalid salary input!")
                return
        elif choice == '4':
            new_dept = input("Enter new department: ")
            new_desig = input("Enter new designation: ")
            try:
                new_salary = float(input("Enter new salary: "))
                employee.update(new_dept, new_desig, new_salary)
                print("✅ All details updated successfully!")
            except ValueError:
                print("❌ Invalid input!")
                return
        else:
            print("❌ Invalid choice!")
            return
        
        self.save_to_csv()
    
    def delete_employee(self, emp_id):
        """Delete an employee by ID"""
        employee = next((emp for emp in self.employees if emp.emp_id == emp_id), None)
        
        if not employee:
            print(f"❌ Employee with ID {emp_id} not found!")
            return
        
        self.employees.remove(employee)
        print(f"✅ Employee Deleted Successfully - {employee.name}")
        self.save_to_csv()
    
    def salary_statistics(self):
        """Display salary statistics"""
        if not self.employees:
            print("\n❌ No employees found in the system!")
            return
        
        salaries = [emp.salary for emp in self.employees]
        highest = max(salaries)
        lowest = min(salaries)
        average = sum(salaries) / len(salaries)
        total = len(self.employees)
        
        print("\n" + "="*50)
        print("📊 SALARY STATISTICS")
        print("="*50)
        print(f"Highest Salary: ₹{highest:,.2f}")
        print(f"Lowest Salary:  ₹{lowest:,.2f}")
        print(f"Average Salary: ₹{average:,.2f}")
        print(f"Total Employees: {total}")
        print("="*50 + "\n")
    
    def save_to_csv(self, filename="employees.csv"):
        """Export employee data to CSV file"""
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(['Employee ID', 'Name', 'Department', 'Designation', 'Salary'])
                for emp in self.employees:
                    writer.writerow([emp.emp_id, emp.name, emp.department, emp.designation, emp.salary])
            print(f"✅ Data exported to '{filename}' successfully!")
            return True
        except Exception as e:
            print(f"❌ Error saving to file: {str(e)}")
            return False
    
    def save_to_txt(self, filename="employees.txt"):
        """Export employee data to TXT file"""
        try:
            with open(filename, 'w', encoding='utf-8') as file:
                file.write("="*75 + "\n")
                file.write(f"EMPLOYEE MANAGEMENT SYSTEM - DATA EXPORT\n")
                file.write(f"Export Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                file.write("="*75 + "\n\n")
                
                file.write(f"{'ID':<8} {'Name':<20} {'Department':<15} {'Designation':<15} {'Salary':<10}\n")
                file.write("-"*75 + "\n")
                
                for emp in self.employees:
                    file.write(f"{emp.emp_id:<8} {emp.name:<20} {emp.department:<15} {emp.designation:<15} ₹{emp.salary:<9.2f}\n")
                
                file.write("\n" + "="*75 + "\n")
                file.write(f"Total Employees: {len(self.employees)}\n")
            
            print(f"✅ Data exported to '{filename}' successfully!")
            return True
        except Exception as e:
            print(f"❌ Error saving to file: {str(e)}")
            return False
    
    def load_from_csv(self, filename="employees.csv"):
        """Load employee data from CSV file"""
        if not os.path.exists(filename):
            return
        
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                reader = csv.reader(file)
                next(reader)  # Skip header
                for row in reader:
                    if len(row) == 5:
                        emp_id, name, dept, desig, salary = row
                        self.employees.append(Employee(
                            int(emp_id), name, dept, desig, float(salary)
                        ))
        except Exception as e:
            print(f"⚠️  Could not load data from file: {str(e)}")
    
    def read_csv(self, filename="employees.csv"):
        """Read and display CSV file contents"""
        if not os.path.exists(filename):
            print(f"❌ File '{filename}' not found!")
            return
        
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                print(f"\n📄 Contents of {filename}:")
                print("="*75)
                print(file.read())
                print("="*75 + "\n")
        except Exception as e:
            print(f"❌ Error reading file: {str(e)}")
    
    def salary_increment_calculator(self):
        """Bonus: Calculate salary increment for employees"""
        if not self.employees:
            print("\n❌ No employees found in the system!")
            return
        
        try:
            increment_percent = float(input("Enter increment percentage (e.g., 10 for 10%): "))
            
            print("\n" + "="*75)
            print(f"SALARY INCREMENT CALCULATOR - {increment_percent}% Increment")
            print("="*75)
            print(f"{'ID':<8} {'Name':<20} {'Current Salary':<18} {'New Salary':<18}")
            print("-"*75)
            
            total_current = 0
            total_new = 0
            
            for emp in self.employees:
                new_salary = emp.salary * (1 + increment_percent/100)
                total_current += emp.salary
                total_new += new_salary
                print(f"{emp.emp_id:<8} {emp.name:<20} ₹{emp.salary:<17.2f} ₹{new_salary:<17.2f}")
            
            print("-"*75)
            increment_cost = total_new - total_current
            print(f"Total Current Payroll: ₹{total_current:,.2f}")
            print(f"Total New Payroll:     ₹{total_new:,.2f}")
            print(f"Additional Cost:       ₹{increment_cost:,.2f}")
            print("="*75 + "\n")
        except ValueError:
            print("❌ Invalid input!")
    
    def department_wise_count(self):
        """Bonus: Display department-wise employee count"""
        if not self.employees:
            print("\n❌ No employees found in the system!")
            return
        
        dept_count = {}
        for emp in self.employees:
            dept_count[emp.department] = dept_count.get(emp.department, 0) + 1
        
        print("\n" + "="*40)
        print("📊 DEPARTMENT-WISE EMPLOYEE COUNT")
        print("="*40)
        for dept, count in sorted(dept_count.items()):
            print(f"{dept:<25} {count} employees")
        print("="*40 + "\n")
    
    def search_by_department(self):
        """Bonus: Search employees by department"""
        dept = input("Enter department name: ")
        found = [emp for emp in self.employees if emp.department.lower() == dept.lower()]
        
        if found:
            print(f"\n✅ Found {len(found)} employee(s) in {dept} department:\n")
            print("="*75)
            print(f"{'ID':<8} {'Name':<20} {'Designation':<15} {'Salary':<10}")
            print("="*75)
            for emp in found:
                print(f"{emp.emp_id:<8} {emp.name:<20} {emp.designation:<15} ₹{emp.salary:<9.2f}")
            print("="*75 + "\n")
        else:
            print(f"\n❌ No employees found in {dept} department!\n")
    
    def sort_by_salary(self):
        """Bonus: Sort and display employees by salary"""
        if not self.employees:
            print("\n❌ No employees found in the system!")
            return
        
        sorted_emps = sorted(self.employees, key=lambda x: x.salary, reverse=True)
        
        print("\n" + "="*75)
        print("EMPLOYEES SORTED BY SALARY (Highest to Lowest)")
        print("="*75)
        print(f"{'ID':<8} {'Name':<20} {'Department':<15} {'Designation':<15} {'Salary':<10}")
        print("="*75)
        
        for emp in sorted_emps:
            print(f"{emp.emp_id:<8} {emp.name:<20} {emp.department:<15} {emp.designation:<15} ₹{emp.salary:<9.2f}")
        
        print("="*75 + "\n")


def display_main_menu():
    """Display main menu"""
    print("\n" + "="*50)
    print("🏢 EMPLOYEE MANAGEMENT SYSTEM")
    print("="*50)
    print("1.  Add Employee")
    print("2.  View All Employees")
    print("3.  Search Employee")
    print("4.  Update Employee")
    print("5.  Delete Employee")
    print("6.  Salary Statistics")
    print("7.  Export Data (CSV)")
    print("8.  Export Data (TXT)")
    print("9.  Read CSV File")
    print("\n--- BONUS FEATURES ---")
    print("10. Salary Increment Calculator")
    print("11. Department-wise Employee Count")
    print("12. Search by Department")
    print("13. Sort Employees by Salary")
    print("14. Exit")
    print("="*50)


def main():
    """Main function to run the Employee Management System"""
    system = EmployeeManagementSystem()
    
    # Sample data (comment out if you want to start fresh)
    if len(system.employees) == 0:
        print("📝 Loading sample data...\n")
        system.add_employee(101, "Soham", "IT", "Developer", 50000)
        system.add_employee(102, "Rahul", "HR", "Manager", 65000)
        system.add_employee(103, "Priya", "Finance", "Analyst", 55000)
        system.add_employee(104, "Amit", "IT", "Senior Developer", 75000)
        system.add_employee(105, "Neha", "Marketing", "Coordinator", 45000)
    
    while True:
        display_main_menu()
        choice = input("Enter your choice (1-14): ").strip()
        
        try:
            if choice == '1':
                print("\n--- ADD EMPLOYEE ---")
                emp_id = int(input("Enter Employee ID: "))
                name = input("Enter Employee Name: ")
                department = input("Enter Department: ")
                designation = input("Enter Designation: ")
                salary = input("Enter Salary: ")
                system.add_employee(emp_id, name, department, designation, salary)
            
            elif choice == '2':
                print("\n--- VIEW ALL EMPLOYEES ---")
                system.view_all_employees()
            
            elif choice == '3':
                print("\n--- SEARCH EMPLOYEE ---")
                search_type = input("Search by (ID/Name): ").strip()
                if search_type.lower() in ['id', 'name']:
                    search_value = input(f"Enter {search_type}: ")
                    system.search_employee(search_type, search_value)
                else:
                    print("❌ Invalid search type!")
            
            elif choice == '4':
                print("\n--- UPDATE EMPLOYEE ---")
                emp_id = int(input("Enter Employee ID to update: "))
                system.update_employee(emp_id)
            
            elif choice == '5':
                print("\n--- DELETE EMPLOYEE ---")
                emp_id = int(input("Enter Employee ID to delete: "))
                confirm = input("Are you sure? (yes/no): ").lower()
                if confirm == 'yes':
                    system.delete_employee(emp_id)
                else:
                    print("❌ Deletion cancelled!")
            
            elif choice == '6':
                system.salary_statistics()
            
            elif choice == '7':
                system.save_to_csv()
            
            elif choice == '8':
                system.save_to_txt()
            
            elif choice == '9':
                system.read_csv()
            
            elif choice == '10':
                system.salary_increment_calculator()
            
            elif choice == '11':
                system.department_wise_count()
            
            elif choice == '12':
                system.search_by_department()
            
            elif choice == '13':
                system.sort_by_salary()
            
            elif choice == '14':
                print("\n✅ Thank you for using Employee Management System!")
                print("👋 Goodbye!\n")
                break
            
            else:
                print("❌ Invalid choice! Please enter a number between 1 and 14.")
        
        except ValueError:
            print("❌ Invalid input! Please enter valid data.")
        except Exception as e:
            print(f"❌ An error occurred: {str(e)}")


if __name__ == "__main__":
    main()
