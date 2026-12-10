# Healthcare Governance System

## 1. Project Overview

The Healthcare Governance System is a Python-based prototype designed to demonstrate data governance, patient information privacy and cybersecurity controls in a small healthcare facility.

The system uses Python and SQLite to manage healthcare information while applying access restrictions, authentication, encryption, audit logging and backup management.

## 2. Main Features

- **User authentication:** Secure password hashing and account verification.
- **Multi-factor authentication:** Time-based one-time password (TOTP) verification.
- **Role-based access control:** Different access permissions for Administrators, Doctors, Nurses, Receptionists and IT Officers.
- **Patient data protection:** Encryption of sensitive patient information stored in the database.
- **Audit logging:** Recording of important system activities and denied access attempts.
- **Account protection:** Failed-login tracking, account lockout and MFA lockout.
- **Backup management:** Database backup, restoration permissions and backup retention controls.
- **Risk and incident management:** Support for recording and managing healthcare security risks and incidents.

## 3. Technologies Used

- Python
- SQLite
- Cryptography
- PyOTP
- Visual Studio Code
- PowerShell

## 4. Project Requirements

Install Python and ensure that it is available from the Windows command line.

The project dependencies are listed in `requirements.txt`.

Install the dependencies using:

```powershell
python -m pip install -r requirements.txt
```

## 5. Running the Application

Open a terminal in the project folder and start the application:

```powershell
python main.py
```

On the first run the application:

1. Creates the SQLite database (`healthcare.db`).
2. Creates the encryption key used for patient data and MFA secrets, stored outside the project folder so it is never copied into backups:
   - Windows: `%USERPROFILE%\AppData\Local\Healthcare_Governance_System\fernet.key`
   - macOS and Linux: `~/.healthcare_governance_system/fernet.key`
   - Set the `HGS_KEY_DIR` environment variable to keep the key somewhere else, such as a secured drive.
3. Asks you to create the first administrator account.
4. Asks the administrator to enroll in MFA with an authenticator app (Google Authenticator, Microsoft Authenticator or similar).

Other staff accounts can then be added from the administrator menu, or all four staff roles at once with `python staff_setup.py`.

Keep a secure copy of the encryption key. Without it, encrypted patient fields and MFA secrets cannot be read, and the application stops with an error rather than creating a new key.

## 6. Running Security Tests

Run every test and verification script with one command:

```powershell
python run_all_tests.py
```

The runner prepares the database, the encryption key and the test accounts it needs (`healthadmin`, `doctor_test`, `nursetest`, `receptiontest`, `ittest` and an inactive account), so it also works on a fresh clone. It then runs all 35 scripts and prints PASS or FAIL for each, followed by a summary. Test accounts use random passwords and only fictional patient data.

The backup tests use the newest backup in the `backups` folder and create one first if none exists.

Individual tests can still be run on their own, for example:

```powershell
python test_password_hashing.py
python test_mfa_security.py
python test_patient_encryption.py
python test_patient_privacy.py
```

## 7. Project Structure

The project contains the following main application modules:

- `main.py` – Application entry point and main interface.
- `database.py` – Database operations and audit records.
- `auth.py` – User authentication.
- `mfa.py` – Multi-factor authentication.
- `access_control.py` – Role-based permissions.
- `security.py` – Security-related functions.
- `encryption.py` – Data encryption and decryption.
- `patient_records.py` – Patient information management.
- `backup_management.py` – Database backup and restoration.
- `backup_retention.py` – Backup retention and cleanup.
- `risk_management.py` – Risk management.
- `incident_management.py` – Incident management.
- `it_management.py` – IT administration functions.
- `staff_setup.py` – Staff account setup.
- `migrate_patient_data.py` – Patient data migration.

## 8. Security and Privacy Considerations

The prototype demonstrates several security measures, including password hashing, MFA, role-based access, encryption of sensitive patient fields, audit logging and restricted backup operations.

Only fictional patient information should be used during testing.

Database files, encryption keys, credentials, backup files and other sensitive information should not be included in shared source-code submissions.

## 9. Limitations and Future Improvements

The current implementation is an academic prototype and is not approved for live clinical deployment.

Further work would include:

- Independent security assessment and penetration testing.
- Approved backup and disaster recovery arrangements.
- Off-site and securely managed backup storage.
- Formal approval of recovery time and recovery point objectives.
- Improved session management and monitoring.
- Formal operational approval of data retention and disposal procedures.
- Further testing under realistic healthcare operating conditions.

## 10. Conclusion

The project demonstrates how data governance and cybersecurity controls can be incorporated into a small healthcare information system. It provides a practical foundation for protecting patient information, controlling staff access and improving accountability.