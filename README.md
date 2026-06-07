# Cash Check Monitoring Tool

## Overview

The Cash Check Monitoring Tool is a web-based application developed using Flask and SQLite for monitoring daily cash check submissions from service centres.

The system allows users to:

- Capture daily cash check submissions
- Monitor cash limits by service centre
- Identify exceptions when limits are exceeded
- Approve or reject submissions through a manager workflow
- Search records
- Export records to CSV format

---

## Features

### Submission Management

- Capture service centre submissions
- Store records in SQLite database
- Track business date and transaction amounts

### Cash Limit Validation

The system automatically validates cash amounts against predefined service centre limits.

| Service Centre | Cash Limit |
|---------------|-----------:|
| Harare Main | 10,000 |
| Borrowdale | 8,000 |
| Chitungwiza | 7,000 |

### Exception Monitoring

If the submitted cash amount exceeds the allowed limit:

```text
Exception = YES
```

Otherwise:

```text
Exception = NO
```

### Dashboard

The dashboard provides:

- Total submissions
- Pending approvals
- Approved records
- Rejected records
- Exception records

### Approval Workflow

Managers can:

- Approve submissions
- Reject submissions

### Search Functionality

Users can search records by service centre.

### CSV Export

Records can be exported to CSV format for reporting and analysis.

---

## Technologies Used

- Python 3
- Flask
- SQLite
- HTML5
- Bootstrap 5

---

## Project Structure

```text
Cash_check_monitor/
│
├── app.py
├── README.md
├── requirements.txt
├── database_setup.sql
├── sample_data.sql
├── cashcheck.db
│
├── templates/
│   ├── index.html
│   ├── dashboard.html
│   └── manager.html
│
└── static/
```

---

## Installation and Setup

### Step 1: Extract Project

Extract the ZIP file to your preferred location.

### Step 2: Open Terminal

Navigate to the project directory.

Example:

```bash
cd Cash_check_monitor
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run Application

```bash
python app.py
```

### Step 5: Open Browser

Open:

```text
http://127.0.0.1:5000
```

---

## Database Configuration

The application uses SQLite.

Database file:

```text
cashcheck.db
```

The database and required tables are automatically created when the application starts.

Alternatively, the database structure can be created using:

```text
database_setup.sql
```

---

## Sample Data

Sample records are provided in:

```text
sample_data.sql
```

These records can be used for testing and demonstration purposes.

---

## Application Workflow

### User Submission

1. User enters cash check details.
2. System validates cash limits.
3. Record is saved to the database.
4. Dashboard is updated automatically.

### Manager Approval

1. Manager opens the Manager Screen.
2. Manager reviews submissions.
3. Manager approves or rejects records.
4. Approval status is updated.

### Reporting

1. User opens Dashboard.
2. User clicks Export CSV.
3. Report downloads automatically.

---

## Routes

| Route | Description |
|---------|-------------|
| / | Submission Form |
| /dashboard | Dashboard |
| /manager | Manager Approval Screen |
| /export | Export Records to CSV |

---

## Assumptions

- SQLite is used as the database engine.
- No user authentication is implemented.
- Service centre limits are predefined in the application.
- CSV export includes all records.

---

## Author

Adias Nyamupfukudza

Graduate Trainee Assessment Submission