def calculate_payroll(filename):
    dept_costs = {}
    overtime_staff = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = line.split(",")
            if len(parts) != 4:
                continue

            name, dept, hours_str, rate_str = parts

            try:
                hours = float(hours_str)
                rate = float(rate_str)
            except ValueError:
                continue  

            pay = hours * rate

            if dept in dept_costs:
                dept_costs[dept] += pay
            else:
                dept_costs[dept] = pay

            if hours > 40:
                overtime_staff.append((name, int(hours)))

    return dept_costs, overtime_staff


def generate_payroll_report(dept_costs, overtime_staff):
    with open("payroll_summary.txt", "w") as file:
        file.write("DEPARTMENT WAGE COSTS\n")
        file.write("---------------------\n")

        for dept, cost in dept_costs.items():
            file.write(f"{dept}: ${cost:.2f}\n")

        file.write("\n")
        file.write("OVERTIME ALERTS (> 40 Hours)\n")
        file.write("----------------------------\n")

        for name, hours in overtime_staff:
            file.write(f"{name} ({hours} hours)\n")


dept_costs, overtime_staff = calculate_payroll("timesheet.txt")
generate_payroll_report(dept_costs, overtime_staff)
