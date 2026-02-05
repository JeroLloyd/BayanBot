import os
import random
import datetime
from faker import Faker
from typing import List, Dict

# Initialize Faker
# We use 'en_PH' primarily as it is more complete than 'tl_PH' for non-name data
fake = Faker(['en_PH']) 

class BarangayScenarioEngine:
    def __init__(self):
        self.barangay_name = "Barangay San Guillermo"
        self.current_year = datetime.date.today().year
        # Ensure output directories exist (Engineering Best Practice)
        os.makedirs("data/raw_policies", exist_ok=True)
        os.makedirs("data/synthetic_logs", exist_ok=True)
        
    def generate_clearance_policy(self) -> Dict:
        """Generates the rules for Barangay Clearance."""
        fees = {
            "Student": 0,
            "Employment": 50,
            "Business (Small)": 500,
            "Business (Medium)": 1000
        }
        
        reqs = [
            "Valid ID (Government issued)",
            "Cedula (Community Tax Certificate)",
            "Proof of Billing"
        ]
        
        policy_text = f"""
# POLICY: BARANGAY CLEARANCE ISSUANCE
**Effectivity:** January {self.current_year}
**Authority:** Barangay Ordinance No. {random.randint(10,99)}-{self.current_year}

## 1. PURPOSE
The Barangay Clearance confirms that the applicant is a law-abiding resident with no derogatory record in the local blotter.

## 2. FEE SCHEDULE
| Purpose | Fee (PHP) |
| :--- | :--- |
| Student / Scholarship | FREE |
| Local Employment | ₱{fees['Employment']} |
| Business Permit (Sari-sari Store) | ₱{fees['Business (Small)']} |
| Business Permit (General) | ₱{fees['Business (Medium)']} |

## 3. REQUIREMENTS
To process your request, please present:
{chr(10).join(['* ' + r for r in reqs])}

## 4. PROCESS FLOW
1. Present requirements at Window 1 (Secretary).
2. Pay the corresponding fee at the Treasurer's Office.
3. Wait for the Kapitan's signature.
4. Claim document at Window 2.

**Note:** Processing time is approximately 15-30 minutes.
"""
        return {
            "topic": "clearance",
            "title": "Barangay Clearance Guidelines",
            "content": policy_text,
            "metadata": {"type": "ordinance", "validity": "6 months"}
        }

    def generate_health_schedule(self) -> Dict:
        """Generates the weekly health center schedule."""
        services = [
            "Vaccination (Measles/Flu)", "Prenatal Checkup", 
            "Hypertension Monitoring", "General Consultation", 
            "Dental Mission"
        ]
        
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
        schedule_md = "| Day | Service | Time |\n| :--- | :--- | :--- |\n"
        
        for day in days:
            service = random.choice(services)
            schedule_md += f"| {day} | {service} | 8:00 AM - 12:00 PM |\n"
        
        # FIX: Use numerify to force PH mobile format (09xx) and landline (8xxx)
        hotline_mobile = fake.numerify("09##-###-####")
        hotline_landline = fake.numerify("8###-####")
            
        policy_text = f"""
# ADVISORY: HEALTH CENTER SCHEDULE
**Location:** San Guillermo Health Center (Zone 3)
**Doctor in Charge:** Dr. {fake.last_name()}

## WEEKLY SERVICES
{schedule_md}

## EMERGENCY PROTOCOLS
* For life-threatening emergencies, call the District Hospital immediately.
* Barangay Ambulance Hotline: **{hotline_mobile}**
* Landline: **{hotline_landline}**
"""
        return {
            "topic": "health",
            "title": "Health Center Weekly Schedule",
            "content": policy_text,
            "metadata": {"type": "schedule", "location": "Zone 3"}
        }

    def generate_blotter_rules(self) -> Dict:
        """Generates rules for filing complaints (Lupon)."""
        return {
            "topic": "justice",
            "title": "Katarungang Pambarangay (Blotter) Guidelines",
            "content": f"""
# GUIDELINES: FILING A COMPLAINT (BLOTTER)
**Jurisdiction:** {self.barangay_name} Lupon Tagapamayapa

## 1. WHAT CAN BE FILED?
* Noise complaints (Videoke after 10 PM)
* Neighborhood disputes (Away-kapitbahay)
* Unsettled debts (collection of sums less than ₱100,000)
* Slight physical injuries

## 2. FILING PROCEDURE
1. Visit the Barangay Hall and look for the 'Lupon' officer.
2. Fill out the Complaint Form (Form KP-7).
3. A summon will be issued to the respondent within 3 days.

## 3. AMICABLE SETTLEMENT
All cases must go through mediation before they can be filed in court. If you skip this step, the court will dismiss your case.
""",
            "metadata": {"type": "legal", "urgency": "high"}
        }

    def run(self):
        """Generates the full knowledge base."""
        knowledge_base = [
            self.generate_clearance_policy(),
            self.generate_health_schedule(),
            self.generate_blotter_rules()
        ]
        
        # Save to individual Markdown files
        for doc in knowledge_base:
            filename = f"data/raw_policies/{doc['topic']}_policy.md"
            with open(filename, "w", encoding="utf-8") as f:
                f.write(doc['content'])
            print(f"[SUCCESS] Generated {filename}")

if __name__ == "__main__":
    engine = BarangayScenarioEngine()
    engine.run()