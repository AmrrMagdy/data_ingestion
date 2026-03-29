## Installation & Setup

### Environment Configuration
Ensure you have **Python 3.9+** installed. It is recommended to use a virtual environment to manage dependencies. Also Recommended to use SQLite Viewer VSCode extension to view DB

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install required packages
pip install -r requirements.txt

# Run the server
python -m uvicorn app.main:app --reload

```
## Assumptions
An assumption was made that every ingested reading must belong to a pre-registered sensor. This prevents unauthorized hardware. So in real world scenario, sensor_id would be a foreign key to another table that refers to the registered sensor

Another assumption is that the API response will be displayed on UI (e.g. ReactJS) so the error messages is generic for user display while the actual technical error is written internally within a log file for future debugging.

The deployment of this task is assumed to be on a linux VM


## System Design
To handle multiple sensors, database must be changed into a time series friendly DB or postgresql this will handle better I/O mechanism a the network.

Buffering mechanism must be created, due to the large amount of data in small amount of time. The best is to separate the ingestion service from writing to DB in this approach apache kafka would be a good option

Another approach is tohorizontally scale  for better processing by increasing Uvicorn processes (Gunicorn in production) these scales can be better managed by apache or nginx to handle load balancing

An essential part of the design is to monitor hardware resources, concurrent requests and database I/O operations in order to fine tune the number of workers and kafka configurations

Running these services using containers would be way better for load balancing, horizontal or even vertical scaling. Depending on the amount of instances running, kubernetes might be used for orchestrating these containers.

For fault tolerance, if horizontal scaling is used,  an IaC and configuration manager for the vm Ansible, terraform should be made to deploy on multiple instances without repeating the same configurations to avoid any human errors.

For backups, old data must be saved on archive (e.g. s3 glacier) while recent data should be stored on db as it is with an on premise backup. Due to the large amount of sensor data, it might be very costy to fully rely on cloud services. The retrieval rate and amount of sensors would contribute in this decision.











