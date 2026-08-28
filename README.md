Smart Property Management System

A backend REST API for managing properties, buildings, units, tenants, leases, rent invoices, payments, maintenance requests, facilities, parking, utilities, visitors, notifications, and audit records.

The system is built using FastAPI and SQLAlchemy and provides authentication, role-based access control, database management, API validation, migrations, and automated testing.

Project Overview

The Smart Property Management System is designed to provide a centralized backend platform for property owners, administrators, property managers, staff, and tenants to manage day-to-day property operations.

The application exposes RESTful APIs for managing property-related information and operational activities. It uses JWT-based authentication and role-based authorization to protect APIs and control access to different operations.

The project follows a modular architecture using FastAPI routers, Pydantic schemas, SQLAlchemy ORM models, database sessions, authentication utilities, and automated tests.

Key Features

* User registration and authentication
* JWT-based authentication
* Role-based authorization
* User profile management
* Property management
* Building management
* Unit management
* Tenant management
* Lease management
* Rent invoice management
* Payment management
* Maintenance request management
* Facility management
* Facility booking management
* Parking management
* Utility management
* Utility invoice management
* Visitor management
* Notification management
* Audit logging
* Request and response validation using Pydantic
* SQLAlchemy ORM-based database access
* Database migrations using Alembic
* Swagger/OpenAPI documentation
* Automated unit and integration testing
* SQLite support for development and testing
* PostgreSQL support through database configuration

Technology Stack

Backend:

* Python
* FastAPI
* Uvicorn

Database:

* SQLite
* PostgreSQL

ORM:

* SQLAlchemy

Validation:

* Pydantic

Authentication:

* JWT
* Password hashing

Database Migration:

* Alembic

Testing:

* Pytest

API Testing and Documentation:

* Swagger UI
* Postman
* Thunder Client

Development Environment:

* Visual Studio Code
* Windows PowerShell

System Architecture

The application follows a layered backend architecture.

Client / API Consumer
|
v
FastAPI Application
|
+-------------------------+
|                         |
v                         v
Authentication &            Request Validation
Authorization                    |
|                         |
+------------+------------+
|
v
Business Logic
|
v
SQLAlchemy ORM
|
v
Database
SQLite / PostgreSQL

Supporting components include:

* Alembic for database migrations
* Pytest for automated testing
* Swagger/OpenAPI for API documentation
* JWT authentication for secured API access
* Audit logging for tracking important system operations

Project Structure

smart_property_management/
│
├── app/
│   ├── models/
│   │   ├── audit_log.py
│   │   ├── building.py
│   │   ├── facility.py
│   │   ├── facility_booking.py
│   │   ├── lease.py
│   │   ├── maintenance.py
│   │   ├── notification.py
│   │   ├── parking.py
│   │   ├── payment.py
│   │   ├── property.py
│   │   ├── rent_invoice.py
│   │   ├── tenant.py
│   │   ├── unit.py
│   │   ├── user.py
│   │   ├── utility.py
│   │   ├── utility_invoice.py
│   │   └── visitor.py
│   │
│   ├── routes/
│   │   ├── authentication and other API routers
│   │   └── ...
│   │
│   ├── schemas/
│   │   └── Pydantic request and response schemas
│   │
│   ├── services/
│   │   └── Application and business logic
│   │
│   ├── database.py
│   ├── main.py
│   └── ...
│
├── alembic/
│   └── Database migration files
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── conftest.py
│
├── docs/
│   ├── er_diagram.png
│   ├── architecture_diagram.png
│   ├── Swagger screenshots
│   └── Postman collection
│
├── .env
├── .env.example
├── .gitignore
├── alembic.ini
├── requirements.txt
├── pytest.ini
├── README.md
└── property_management.db

Database Design

The system contains the following main entities.

1. User

Stores application users and authentication information.

Main fields include:

* id
* full_name
* email
* phone
* hashed_password
* role
* is_active
* created_at
* updated_at

2. Property

Stores the main property information.

Main fields include:

* id
* property_name
* property_type
* address
* city
* state
* total_area
* total_units
* status

3. Building

Represents buildings associated with properties.

Main fields include:

* id
* property_id
* building_name
* building_type
* total_floors
* total_units
* status

Relationship:

* One Property can have many Buildings.
* Each Building belongs to one Property.

4. Unit

Represents individual units within buildings.

Main fields include:

* id
* building_id
* unit_number
* unit_type
* floor_number
* area
* status

Relationship:

* One Building can have many Units.
* Each Unit belongs to one Building.

5. Tenant

Stores tenant information.

Main fields include:

* id
* full_name
* email
* phone
* status

6. Lease

Stores rental lease information between tenants and units.

Main fields include:

* id
* tenant_id
* unit_id
* start_date
* end_date
* monthly_rent
* security_deposit
* status

Relationships:

* A Tenant can have multiple Leases.
* A Unit can have multiple Lease records over time.
* Each Lease belongs to a Tenant and a Unit.

7. Rent Invoice

Stores rental invoices generated for leases.

Main fields include:

* id
* lease_id
* invoice_number
* invoice_date
* due_date
* amount
* paid_amount
* status

Relationship:

* One Lease can have multiple Rent Invoices.
* Each Rent Invoice belongs to one Lease.

8. Payment

Stores payments made against rent invoices.

Main fields include:

* id
* rent_invoice_id
* payment_date
* amount
* payment_method
* transaction_reference
* status

Relationship:

* One Rent Invoice can have multiple Payments.
* Each Payment belongs to one Rent Invoice.

9. Maintenance

Stores maintenance requests related to units.

Main fields include:

* id
* unit_id
* title
* description
* priority
* status
* assigned_to
* requested_at
* completed_at

Relationships:

* One Unit can have multiple Maintenance Requests.
* A Maintenance Request can optionally be assigned to a User.

10. Facility

Stores facilities available within properties.

Main fields include:

* id
* property_id
* facility_name
* facility_type
* description
* location
* status

Relationship:

* One Property can have multiple Facilities.

11. Facility Booking

Stores bookings made for facilities.

This entity connects facility usage with users and booking information.

12. Parking

Stores parking information associated with units.

Main fields include:

* id
* unit_id
* parking_number
* parking_type
* vehicle_number
* status

Relationship:

* Parking records are associated with Units.

13. Utility

Stores utility consumption and billing information for units.

Main fields include:

* id
* unit_id
* utility_type
* billing_period
* previous_reading
* current_reading
* units_consumed
* rate_per_unit
* amount
* due_date
* status

Relationship:

* One Unit can have multiple Utility records.

14. Utility Invoice

Stores utility invoice information generated for utility usage.

15. Visitor

Stores visitor information for properties.

Main fields include:

* id
* property_id
* visitor_name
* phone
* purpose
* vehicle_number
* entry_time
* exit_time
* status

Relationship:

* One Property can have multiple Visitor records.

16. Notification

Stores notifications associated with users.

Main fields include:

* id
* user_id
* title
* message
* notification_type
* is_read
* created_at

Relationship:

* One User can have multiple Notifications.

17. Audit Log

Stores system activity and audit information for tracking operations.

Entity Relationships

The main database relationships include:

* Property 1-to-many Building
* Building 1-to-many Unit
* Tenant 1-to-many Lease
* Unit 1-to-many Lease
* Lease 1-to-many Rent Invoice
* Rent Invoice 1-to-many Payment
* Unit 1-to-many Maintenance Request
* User 1-to-many Maintenance assignments
* Property 1-to-many Facility
* Facility 1-to-many Facility Booking
* Unit 1-to-many Parking records
* Unit 1-to-many Utility records
* Unit 1-to-many Utility Invoice records
* Property 1-to-many Visitor
* User 1-to-many Notification
* User 1-to-many Audit Log records

The complete database relationship structure is documented in the ER diagram located in the docs directory.

Authentication

The application uses JWT-based authentication.

Typical authentication flow:

1. User registers an account.
2. The password is securely hashed before storage.
3. User logs in with valid credentials.
4. The server validates the credentials.
5. A JWT access token is generated.
6. The client sends the token in the Authorization header.
7. Protected endpoints validate the token.
8. Role-based authorization determines whether the user can perform the requested operation.

Authorization header format:

Authorization: Bearer <access_token>

API Documentation

The project uses FastAPI's automatic OpenAPI documentation.

After starting the application, Swagger UI can be accessed at:

http://127.0.0.1:8000/docs

Alternative OpenAPI documentation:

http://127.0.0.1:8000/redoc

Swagger UI can be used to:

* View available endpoints
* Review request and response schemas
* Test API endpoints
* Authenticate using JWT tokens
* Verify API responses
* Understand API validation requirements

Installation

Prerequisites

Make sure the following are installed:

* Python 3.10 or higher
* pip
* Git
* SQLite or PostgreSQL
* Postman or another API client, if required

Clone the Repository

git clone <your-github-repository-url>

cd smart_property_management

Create a Virtual Environment

Windows PowerShell:

python -m venv venv

Activate the virtual environment:

.\venv\Scripts\Activate.ps1

Install Dependencies

pip install -r requirements.txt

Environment Configuration

Create a `.env` file based on `.env.example`.

Example:

DATABASE_URL=sqlite:///./property_management.db
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

Use a strong secret key in a real deployment environment.

Do not commit the `.env` file to GitHub.

The `.env.example` file should be committed so that other developers know which environment variables are required.

Database Setup

The project supports database configuration through environment variables.

For local development, SQLite can be used.

Example:

DATABASE_URL=sqlite:///./property_management.db

For PostgreSQL, configure the appropriate PostgreSQL connection string in `.env`.

Database Migrations

Alembic is used for database schema migrations.

To check the current migration state:

alembic current

To view available migrations:

alembic history

To apply migrations:

alembic upgrade head

When database model changes are made, a new migration can be generated using:

alembic revision --autogenerate -m "describe the change"

Then apply the migration:

alembic upgrade head

Running the Application

Start the FastAPI application using Uvicorn:

uvicorn app.main:app --reload

The application will normally be available at:

http://127.0.0.1:8000

Swagger documentation:

http://127.0.0.1:8000/docs

ReDoc documentation:

http://127.0.0.1:8000/redoc

Testing

The project uses Pytest for automated testing.

Run the complete test suite:

pytest -q

Latest verified test result:

132 passed, 1 warning

Test execution time in the latest run:

23.01 seconds

The test suite covers API functionality, validation, authentication, database operations, and application behavior implemented in the project.

Test Database

The testing environment uses a separate test database configuration so that automated tests do not interfere with the development database.

Test fixtures and database dependencies are configured through the project's test configuration.

API Testing

The APIs can be tested using:

* Swagger UI
* Postman
* Thunder Client

Swagger is recommended for quickly checking the available API endpoints and request/response schemas.

Postman can be used for creating reusable API collections and testing complete API workflows.

Recommended API Testing Flow

A typical API testing sequence is:

1. Register a user.
2. Login with valid credentials.
3. Obtain the JWT access token.
4. Authorize the Swagger/Postman client.
5. Test protected endpoints.
6. Create the required property data.
7. Create buildings and units.
8. Create tenant and lease information.
9. Generate rent invoices.
10. Record payments.
11. Test maintenance functionality.
12. Test facilities and bookings.
13. Test parking and visitor functionality.
14. Test utility and utility invoice functionality.
15. Verify notifications and audit records.

Error Handling

The application uses FastAPI HTTP status codes and validation responses to handle invalid requests.

Common responses include:

* 200 OK
* 201 Created
* 204 No Content
* 400 Bad Request
* 401 Unauthorized
* 403 Forbidden
* 404 Not Found
* 422 Unprocessable Entity

Pydantic validation is used to validate incoming request data before processing.

Security

Security-related features include:

* Password hashing
* JWT authentication
* Protected API endpoints
* Role-based authorization
* Environment-based secret configuration
* Authentication token validation
* Audit logging
* Database constraints and validation

Database and Data Integrity

The system uses SQLAlchemy relationships and foreign keys to maintain relationships between entities.

Examples include:

* Buildings reference Properties.
* Units reference Buildings.
* Leases reference Tenants and Units.
* Rent Invoices reference Leases.
* Payments reference Rent Invoices.
* Maintenance Requests reference Units and optionally Users.
* Notifications reference Users.
* Visitors reference Properties.
* Utilities reference Units.

Foreign-key relationships help maintain referential integrity between related records.

Documentation Files

The `docs` directory contains project documentation and submission materials.

Expected documentation structure:

docs/
│
├── er_diagram.png
├── architecture_diagram.png
├── swagger/
│   └── Swagger screenshots
│
└── Smart_Property_Management.postman_collection.json

ER Diagram

The ER diagram provides a visual representation of the database entities, primary keys, foreign keys, and relationships between the system's tables.

File:

docs/er_diagram.png

Architecture Diagram

The architecture diagram illustrates the application's major components and the flow between the API client, FastAPI application, authentication and validation, business logic, SQLAlchemy ORM, database, migrations, and testing components.

File:

docs/architecture_diagram.png

Project Deliverables

The final project should contain the following deliverables:

* Source code
* README.md
* requirements.txt
* .env.example
* Alembic configuration
* Database migration files
* ER diagram
* Architecture diagram
* Swagger screenshots
* Postman collection
* Unit and integration tests
* GitHub repository

GitHub Repository Checklist

Before submitting the repository, verify that:

* All source code is committed.
* All required API routers are included.
* All models and schemas are included.
* Tests are included.
* Alembic migration files are included.
* README.md is complete.
* `.env.example` is included.
* `.env` is not committed.
* Database files that should not be committed are excluded where appropriate.
* ER diagram is included.
* Architecture diagram is included.
* Swagger screenshots are included.
* Postman collection is included.
* `requirements.txt` contains the required dependencies.
* The project can be installed and started using the instructions in this README.

Running the Project from a Fresh Environment

The complete setup process is:

1. Clone the repository.

git clone <your-github-repository-url>

2. Enter the project directory.

cd smart_property_management

3. Create the virtual environment.

python -m venv venv

4. Activate the virtual environment.

.\venv\Scripts\Activate.ps1

5. Install dependencies.

pip install -r requirements.txt

6. Configure environment variables.

Create `.env` using `.env.example`.

7. Apply database migrations.

alembic upgrade head

8. Start the application.

uvicorn app.main:app --reload

9. Open Swagger.

http://127.0.0.1:8000/docs

10. Run tests.

pytest -q

Project Status

The Smart Property Management System backend has been implemented and tested.

Latest test verification:

132 passed, 1 warning

The remaining work for final delivery consists primarily of documentation and submission preparation, including the ER diagram, architecture diagram, Swagger screenshots, Postman collection, repository cleanup, and final GitHub submission.

Conclusion

The Smart Property Management System provides a modular REST API for managing property-related operations through a secure and structured backend architecture.

The combination of FastAPI, SQLAlchemy, Pydantic, JWT authentication, Alembic, and Pytest provides a maintainable foundation for property management operations, database management, API documentation, and automated testing.
