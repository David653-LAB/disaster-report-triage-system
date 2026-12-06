from dataclasses import dataclass

from database import create_database, get_report_by_id,save_report,get_reports,review_report,update_report_status,create_handoff

@dataclass
class DisasterReport:
    
    description: str
    location: str
    category: str
    urgency: str
    suggested_urgency: str
    status: str = "Pending"

def validate_report(report):
    if not report.description.strip():
        return False
    if not report.location.strip():
        return False
    if not report.category.strip():
        return False
    if report.urgency.lower() not in ["low", "medium", "high", "critical"]:
        return False
    
    return True

def main():
    create_database()
    report = DisasterReport(
        
        description=input("Describe the disaster: "),
        location=input("Enter the location: "),
        category=input("Enter Disaster Category: "),
        urgency=input("State the urgency level (Low, Medium, High, Critical): "),
        suggested_urgency=""
    )
    print("Disaster Report Triage System")
    print(report)



    if validate_report(report):
        suggested_urgency= analyze_report(report)
        report.suggested_urgency= suggested_urgency
        print("AI Suggested Urgency:",suggested_urgency)
        save_report(report)
        print("Report saved successfully.")
    else:
        print("Invalid report. Please ensure all fields are filled correctly and urgency is one of Low, Medium, High, or Critical.")
    
    
    print("\nAvailable Reports:")
    reports = get_reports()

    for saved_report in reports:
        print(saved_report)
    
    report_id =int(input("\nEnter the ID of the report you want to review: "))

    selected_report = get_report_by_id(report_id)

    if selected_report:
        print("\nSelected Report:")
        print(selected_report)
    
    else:
        print("Report not found.")

    if selected_report:
        reviewed_urgency = input(
            "\nEnter the reviewed urgency (Low, Medium, High, Critical): "
        ).strip()

        if reviewed_urgency.lower() in ["low", "medium", "high", "critical"]:
            review_report(report_id,reviewed_urgency.capitalize())
           
            print("\nReport successfully reviewed!")
            print(get_report_by_id(report_id))

        else:
            print("Invalid Urgency Level.")

        print ("\n--- Approval Section ---")

        approver = input("Enter the approver's name: ").strip()

        report_id = int(input("Enter the ID of the reviewed report to approve or decline: "))

        selected_report = get_report_by_id(report_id)

        if selected_report:
            print("\n Selected Report:")
            print(selected_report)

            decision = input("Approve or Decline this report? ").strip().capitalize()

            if decision in ["Approve", "Decline"]:
                new_status=  decision +"d"
                success = update_report_status(report_id,decision + "d")

                if success:
                    print(f"Report succesfully {new_status.lower()}!")

                    if new_status == "Approved":
                        if create_handoff(report_id):
                            print("Simulated handoff created successfully.")
                        else:
                            print("Handoff could not be created.")

                else:
                    print("This report must be reviewed before ut can be approved or declined.")

            else:
                print("Invalid decision. Enter Approve or Decline.")
        else: 
            print("Report not found.")


   

def analyze_report(report):
    description = report.description.lower()
    if "trapped" in description or "people injured" in description:
        return "Critical"

    elif "home" in description or "building" in description:
        return "High"

    elif "flood" in description or "blocked" in description:
        return "Medium"

    else:
        return"Low"

   

if __name__ == "__main__":
    main()