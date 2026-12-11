[🇫🇷 Lire en Français](crisis-command-structure_fr.md) | 🇬🇧 English Version

# Crisis Command Structure

## 1. The Golden Rule: Separation of Duties
During a crisis, the CISO cannot do everything. If the CISO is busy reading firewall logs, they are not managing the Board. We use the "Gold-Silver-Bronze" command structure (borrowed from the military and emergency services).

## 2. The Gold Team (Strategic)
**Role:** Manage the business impact, legal risks, and public reputation. They do not look at technical logs.
- **Members:** CEO, CISO, Legal Counsel (CLO), Chief Communications Officer (CCO), CFO.
- **Frequency:** Meet every 2 hours.
- **Objective:** Approve budgets, decide if the ransom will be paid (usually not), and approve official communications.

## 3. The Silver Team (Tactical)
**Role:** Manage the incident response, coordinate the technical teams, and provide updates to the Gold Team.
- **Members:** SOC Manager, Incident Response Lead, IT Infrastructure Director, DPO.
- **Frequency:** Continuous operational bridge.
- **Objective:** Contain the malware, restore backups, investigate the root cause, and ensure regulatory reporting (NIS2/GDPR) is drafted.

## 4. The Bronze Team (Operational)
**Role:** Execute the technical tasks.
- **Members:** SOC Analysts, System Administrators, Network Engineers, Forensic Investigators.
- **Frequency:** 24/7 shifts.
- **Objective:** Isolate infected servers, reset passwords, restore data, and analyze malware samples.

## 5. The Communication Flow
- **Bronze** reports to **Silver** (e.g., "The ERP is still encrypted, but we saved the HR database").
- **Silver** translates this to **Gold** (e.g., "Operations are down, but we have the data to rebuild. We need 12 hours to restore").
- **Gold** communicates to the **Board** and the **Press**.
