# Routes Reference

MedStore is a server-rendered application (HTML over HTTP), not a JSON REST API.
This document lists the available routes. All routes except `/login` require an
authenticated session; state-changing routes (`POST`) require a valid CSRF token.

## Authentication

| Method | Path        | Description                                  |
| ------ | ----------- | -------------------------------------------- |
| GET    | `/login`    | Login form                                   |
| POST   | `/login`    | Authenticate (rate limited: 10/min)          |
| GET    | `/logout`   | End session                                  |

## Dashboard

| Method | Path | Description                          |
| ------ | ---- | ------------------------------------ |
| GET    | `/`  | Metrics overview + recent bills      |

## Patients

| Method | Path                          | Description                |
| ------ | ----------------------------- | -------------------------- |
| GET    | `/patients/`                  | List (supports `?q=` search) |
| GET    | `/patients/new`               | Add-patient form           |
| POST   | `/patients/new`               | Create patient             |
| POST   | `/patients/<id>/delete`       | Delete patient             |

## Customers

| Method | Path                           | Description       |
| ------ | ------------------------------ | ----------------- |
| GET    | `/customers/`                  | List              |
| GET    | `/customers/new`               | Add-customer form |
| POST   | `/customers/new`               | Create customer   |
| POST   | `/customers/<id>/delete`       | Delete customer   |

## Medicines

| Method | Path                           | Description                 |
| ------ | ------------------------------ | --------------------------- |
| GET    | `/medicines/`                  | List (supports `?q=` search) |
| GET    | `/medicines/new`               | Add-medicine form           |
| POST   | `/medicines/new`               | Create medicine             |
| POST   | `/medicines/<id>/delete`       | Delete medicine             |

## Employees

| Method | Path                           | Description       |
| ------ | ------------------------------ | ----------------- |
| GET    | `/employees/`                  | List              |
| GET    | `/employees/new`               | Add-employee form |
| POST   | `/employees/new`               | Create employee   |
| POST   | `/employees/<id>/delete`       | Delete employee   |

## Billing

| Method | Path             | Description                                   |
| ------ | ---------------- | --------------------------------------------- |
| GET    | `/billing/`      | Bill history                                  |
| GET    | `/billing/new`   | New-bill form (+ available medicines)         |
| POST   | `/billing/new`   | Create bill (validates stock & medicine)      |

## Programmatic use (service layer)

If you need to integrate MedStore's logic, import the service functions inside a
Flask app context:

```python
from medstore import create_app
from medstore.services import create_bill, add_patient

app = create_app()
with app.app_context():
    add_patient(name="Jane Doe", age=33)
    bill = create_bill("Jane Doe", [{"medicine_name": "Dolo 500mg", "quantity": 2}])
    print(bill.total_amount)
```

Available functions include: `create_user`, `authenticate`, `add_patient`,
`list_patients`, `delete_patient`, `add_customer`, `add_medicine`,
`list_medicines`, `add_employee`, `create_bill`, `list_bills`, `dashboard_stats`.
