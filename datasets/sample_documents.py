"""
Sample Legal Documents Generator
Creates sample legal documents for testing
"""

import json

# Sample Terms & Conditions
SAMPLE_TERMS_AND_CONDITIONS = """
TERMS AND CONDITIONS OF SERVICE

Last Updated: January 2024

1. ACCEPTANCE OF TERMS
By accessing and using this service, you accept and agree to be bound by the terms and provision of this agreement.

2. SERVICE DESCRIPTION
We provide digital marketing and social media management services. An annual subscription fee of $499.99 is required.

3. HIDDEN CHARGES AND FEES
3.1 Annual Service Fee: $499.99 per year (billed annually)
3.2 Setup Fee: $99.99 (one-time, non-refundable)
3.3 Late Payment Fee: $25.00 per day after due date
3.4 Premium Features: Additional $10 per feature per month
3.5 Data Export Fee: $150.00 per request
3.6 Account Cancellation Fee: $200.00 if cancelled within first 6 months
3.7 Support Priority Fee: $49.99 per month for priority customer support
3.8 Integration Fee: $50.00 per third-party integration

4. PRIVACY AND DATA USAGE
4.1 Data Collection: We collect your name, email, phone number, IP address, and usage patterns.
4.2 Third-Party Sharing: We may share your data with advertising partners, analytics providers, and marketing firms.
4.3 Data Retention: Your data will be retained indefinitely, even after account deletion.
4.4 Cookie Tracking: We use tracking cookies to monitor your activity across websites.
4.5 Marketing Communications: You will receive weekly promotional emails. Unsubscribe requires paying $10.
4.6 Location Tracking: We track your location through GPS and IP geolocation.
4.7 Resale of Data: We may sell anonymized (but re-identifiable) data to third parties.

5. CANCELLATION AND REFUND POLICY
5.1 Cancellation Fee: You may cancel anytime, but a $300 cancellation fee applies.
5.2 No Refunds: All fees are non-refundable under any circumstances.
5.3 Immediate Termination: Content created may be deleted immediately upon cancellation.
5.4 Data Deletion: Data may be retained for legal purposes indefinitely.
5.5 Notice Period: 30-day notice required before cancellation takes effect.

6. ACT OF GOD AND LIABILITY LIMITATIONS
6.1 Force Majeure: We are not liable for service interruptions due to war, terrorism, pandemic, natural disasters, or government action.
6.2 Pandemic Clause: During health emergencies, refunds will NOT be provided even if services cannot be delivered.
6.3 Limited Liability: Our total liability is limited to one month of service fees.
6.4 No Warranties: Services are provided "as-is" without any guarantees.
6.5 User Responsibility: You assume all risk of using our service.

7. INTELLECTUAL PROPERTY
All content created remains our property. You receive a limited license to view only.

8. DISPUTE RESOLUTION
Any disputes are subject to binding arbitration. Class action is prohibited.

9. CHANGES TO TERMS
We may change these terms anytime without notice. Continued use means acceptance.

10. CONTACT INFORMATION
For questions, email legal@company.com (response time: 90 days or more)
"""

# Sample Rental Agreement
SAMPLE_RENTAL_AGREEMENT = """
RESIDENTIAL LEASE AGREEMENT

This lease agreement ("Agreement") is entered into on January 1, 2024, between:

LANDLORD: John Smith
TENANT: Jane Doe
PROPERTY: 123 Main Street, Apartment 4B

1. LEASE TERM
The lease term is 12 months, commencing on February 1, 2024, and ending January 31, 2025.

2. RENT AND FEES
2.1 Monthly Rent: $1,500 per month
2.2 Security Deposit: $1,500 (non-refundable)
2.3 Pet Deposit: $300 per pet (non-refundable)
2.4 Late Payment Fee: $50 per day (begins day 1 after due date)
2.5 Returned Check Fee: $35 per occurrence
2.6 Key Replacement: $150 per key
2.7 Lock Change Fee: $500 if locks changed without authorization
2.8 Annual Increase: 10% annual increase after first year
2.9 Cleaning Fee: $500 if unit not cleaned to landlord's satisfaction at move-out
2.10 Application Fee: $150 (non-refundable, already paid)

3. PRIVACY AND ENTRY
3.1 Landlord Entry: Landlord may enter property anytime without notice for "any reason."
3.2 Inspections: Random inspections allowed every week without tenant consent.
3.3 Tenant Information: Tenant information will be shared with property management companies and debt collectors.
3.4 Lease Violation Photos: Landlord retains right to photograph tenant belongings and share on social media.
3.5 Guest List: Tenant must provide list of all guests to landlord.
3.6 Surveillance: Landlord may install security cameras inside apartment, including bedrooms and bathrooms.

4. CANCELLATION AND EARLY TERMINATION
4.1 Early Termination Fee: $2,000 if lease broken before completion.
4.2 Remaining Rent Liability: Tenant responsible for rent for duration of lease even if not occupying.
4.3 Re-leasing Attempts: No obligation for landlord to minimize damages or re-lease property.
4.4 No Refunds: Deposits forfeited completely upon vacating.
4.5 Notice Requirement: 60-day notice required before lease end; notice has no effect on fees.
4.6 Lease Break: Breaking lease within first 3 months results in additional $3,000 penalty.

5. FORCE MAJEURE AND ACT OF GOD
5.1 Pandemic Clause: During any health emergency declared by government, tenant remains liable for 100% of rent.
5.2 Natural Disasters: If property damaged by flood, fire, earthquake, or hurricane, tenant still owes full rent.
5.3 War or Terrorism: During war or terrorist attack, utilities and services may be discontinued; rent remains due.
5.4 Power Outages: Tenant liable for rent during extended power outages, even if building uninhabitable.
5.5 Government Action: If property seized by government, tenant owes full lease amount.
5.6 No Compensation: Landlord not liable for any damages or inconvenience from any of the above.

6. UTILITIES AND SERVICES
6.1 Tenant Responsibility: Tenant pays for all utilities (electricity, water, gas, internet).
6.2 Service Interruption: No rent adjustment if utility company fails to provide services.
6.3 Landlord Not Responsible: Landlord not responsible for interrupted services or outages.

7. MAINTENANCE AND REPAIRS
7.1 Tenant Maintenance: Tenant responsible for all repairs except structural.
7.2 Repair Costs: Tenant pays for all repair quotes and work; landlord reimburses "at discretion."
7.3 Emergency Repairs: $1,000+ repairs require landlord approval; tenant pays upfront.

8. HOUSE RULES
8.1 Quiet Hours: 8 PM to 8 AM; violations result in $100 fine per incident.
8.2 Occupancy Limit: Maximum 1 person per 300 square feet (strictly enforced).
8.3 Guest Restrictions: Guests not allowed overnight without written preapproval (takes 30 days).
8.4 Parking: One space only; additional parking is $50/space/day.
8.5 Smoking: Smoking not allowed; smoking detected results in $500 cleaning fee.

9. MOVE-OUT CONDITIONS
9.1 Cleaning Requirement: Unit must be spotless; landlord determines if adequate.
9.2 Damage Inspection: Landlord has sole discretion to determine what constitutes damage.
9.3 Normal Wear and Tear: Not defined; landlord has final say on what is "normal."
9.4 Repainting: Unit must be repainted by tenant at move-out ($500-$1,000).
9.5 Carpet Replacement: Carpet must be replaced even if only 1 year old ($1,500-$2,000).

10. DEFAULT AND EVICTION
If rent is late by even 1 day, landlord can initiate eviction proceedings at tenant's cost.

SIGNED: _________________     DATE: _________________
LANDLORD: John Smith

SIGNED: _________________     DATE: _________________
TENANT: Jane Doe
"""

def create_sample_documents():
    """Create sample documents for testing"""
    
    samples = {
        "terms_and_conditions.txt": SAMPLE_TERMS_AND_CONDITIONS,
        "rental_agreement.txt": SAMPLE_RENTAL_AGREEMENT
    }
    
    return samples

if __name__ == "__main__":
    docs = create_sample_documents()
    for filename, content in docs.items():
        with open(filename, 'w') as f:
            f.write(content)
        print(f"Created {filename}")
    
    print("\nSample documents created successfully!")
