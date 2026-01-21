
employee_dict={}
total_amount=0

file=open("payroll.csv","r") 
content=file.readlines()

for line in range(len(content)):
       if line == 0 :
              continue

       part=content[line]
       name=part.strip().split(",")[1]
       base_salary=int(part.strip().split(",")[2])
       bonus=int(part.strip().split(",")[3])
       deduction=int(part.strip().split(",")[4])
       
       net_salary=base_salary + bonus - deduction
       employee_dict[name]=net_salary

print("-------- Payroll Summary --------")
for i,k in employee_dict.items():
       print(f" {i} - Net Salary: {k}")
       total_amount += k

print(f"\n Total Payroll Amount : {total_amount}")

with open("payroll_summary.csv","w") as f :
       f.write("Name,Net Salary \n")
       for i,k in employee_dict.items():
           f.write(f"{i},{k}\n")
   