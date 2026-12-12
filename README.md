# ATHAR
## Palestinian Heritage Tourism Platform

Discover Palestine, Explore Its Heritage.

## 1. Project Overview

ATHAR is a bilingual heritage tourism platform developed
as a university NoSQL course project.

The platform allows visitors to explore Palestinian
heritage sites, book guided tours and guesthouse stays,
submit reviews, and receive personalized recommendations.

ATHAR integrates five NoSQL database systems using
a polyglot persistence architecture.

## 2. Main Features

- Visitor registration and authentication
- Role-based access control
- Visitor and provider profiles
- Heritage site exploration
- Tour and guesthouse bookings
- Booking status management
- Ratings and written reviews
- Heritage network relationships
- Tourism analytics dashboard
- Arabic and English semantic search
- Smart trip planning
- Redis caching and session management
- Database synchronization
- MongoDB replica set

## 3. Technologies

| Technology | Purpose |
|---|---|
| Python 3.11 | Backend development |
| FastAPI | REST API |
| HTML, CSS, JavaScript | Frontend |
| Chart.js | Data visualization |
| Docker Compose | Database deployment |
| JWT | Authentication |
| Argon2 | Password hashing |
| Sentence Transformers | Text embeddings |

## 4. Database Architecture

| Database | Type | Responsibility |
|---|---|---|
| MongoDB | Document | Core application data |
| Neo4j | Graph | Heritage relationships |
| InfluxDB | Time Series | Tourism analytics |
| Redis | Key-Value | Sessions, caching and rankings |
| Pinecone | Vector | Semantic search |

MongoDB acts as the primary source of truth.

The Transactional Outbox pattern and synchronization
worker propagate relevant changes to the other databases.

The system uses eventual consistency across databases.

## 5. Database Selection

| Selected DBMS | Rejected Alternative | Reason |
|---|---|---|
| MongoDB | CouchDB | Flexible queries and transactions |
| Neo4j | ArangoDB | Graph-focused modeling and Cypher |
| InfluxDB | TimescaleDB | Time-series-focused analytics |
| Redis | Memcached | Sessions, TTL and sorted sets |
| Pinecone | Qdrant | Managed vector database service |

## 6. Project Structure

```text
ATHAR/
├── backend/
│   ├── database/
│   ├── routers/
│   ├── schemas/
│   ├── services/
│   ├── utils/
│   ├── config.py
│   └── main.py
├── frontend/
├── databases/
│   ├── mongodb/
│   ├── neo4j/
│   ├── influxdb/
│   ├── redis/
│   └── pinecone/
├── ATHAR_upgrade/
├── data/
│   ├── demo_seed.json
│   └── graph_seed.json
├── tests/
├── initialize_demo.py
├── initialize_graph.py
├── initialize_events.py
├── initialize_support.py
├── export_demo_data.py
├── generate_dataset.py
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## 7. Prerequisites

- Python 3.11
- Docker Desktop
- Docker Compose
- Git
- Pinecone account and API key
- Internet connection for Pinecone and embedding models

The following installation instructions use Windows
PowerShell.

## 8. Python Environment Setup

Open PowerShell in the ATHAR project directory.

```powershell
python -m venv .venv

.\.venv\Scripts\Activate.ps1

python -m pip install -r requirements.txt

python -m pip check
```

## 9. Environment Configuration

Create the local environment file.

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace all placeholder values
with your own credentials.

Configure a dedicated Pinecone index with:

- Dimension: 384
- Metric: cosine
- Vector type: dense

The Pinecone index must exist before initializing
the application.

Embedding model:

sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2

Never commit the `.env` file to GitHub.

## 10. Start Docker Containers

```powershell
docker compose up -d

docker compose ps
```

| Service | Port |
|---|---|
| MongoDB Primary Candidate | 27017 |
| MongoDB Node 2 | 27018 |
| MongoDB Node 3 | 27019 |
| Redis | 6379 |
| Neo4j HTTP | 7474 |
| Neo4j Bolt | 7687 |
| InfluxDB | 8086 |

Pinecone is hosted externally and does not require
a local Docker container.

## 11. MongoDB Replica Set Initialization

For a fresh Windows installation, open the hosts file
as Administrator.

```text
C:\Windows\System32\drivers\etc\hosts
```

Add the following entries if they do not exist:

```text
127.0.0.1 mongodb
127.0.0.1 mongodb2
127.0.0.1 mongodb3
```

Initialize the replica set once on a new installation.

```powershell
docker exec athar_mongodb mongosh --quiet --eval "rs.initiate({_id:'rs0',members:[{_id:0,host:'mongodb:27017'},{_id:1,host:'mongodb2:27018'},{_id:2,host:'mongodb3:27019'}]})"
```

Verify the replica set.

```powershell
docker exec athar_mongodb mongosh --eval "rs.status()"
```

Wait until one member becomes PRIMARY and the other
two become SECONDARY.

MongoDB URI:

```text
mongodb://mongodb:27017,mongodb2:27018,mongodb3:27019/?replicaSet=rs0
```

## 12. Initialize Sample Data

Use these commands only for a fresh installation
with empty databases and a dedicated Pinecone index.

### Step 1: MongoDB

Preview the exported dataset.

```powershell
python initialize_demo.py
```

Import the dataset.

```powershell
python initialize_demo.py --apply
```

### Step 2: MongoDB Indexes

```powershell
docker cp .\databases\mongodb\indexes.js athar_mongodb:/tmp/indexes.js
```

```powershell
docker exec athar_mongodb mongosh "mongodb://mongodb:27017,mongodb2:27018,mongodb3:27019/?replicaSet=rs0" --file /tmp/indexes.js
```

### Step 3: Neo4j

```powershell
python initialize_graph.py
python initialize_graph.py --apply
```

### Step 4: Pinecone Site Embeddings

```powershell
python databases/pinecone/seed.py
```

### Step 5: Synchronization Events

```powershell
python initialize_events.py
python initialize_events.py --apply
```

### Step 6: Start Synchronization Worker

Open another terminal, activate the virtual
environment and execute:

```powershell
python -m backend.services.sync_service --watch
```

The worker rebuilds:

- Neo4j visit relationships
- InfluxDB tourism events
- Redis site rankings
- Pinecone review embeddings

Verify that pending synchronization tasks reach zero
and that no tasks have failed.

### Step 7: Redis and Demo Accounts

After synchronization completes, execute:

```powershell
python initialize_support.py --apply
```

This initializes Redis city groups and rankings
and prompts for demo account passwords.

No account passwords are included in the
exported dataset.

## 13. Demo Accounts

| Role | Email |
|---|---|
| Administrator | admin@example.com |
| Visitor | athar.visitor@example.com |
| Guide | omar@example.com |
| Guesthouse Provider | mona@example.com |

Passwords are configured during initialization.

## 14. Run the Application

```powershell
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8001
```

Keep the synchronization worker running in
a separate terminal.

## 15. Application URLs

| Service | URL |
|---|---|
| ATHAR Website | http://127.0.0.1:8001/app |
| Swagger API | http://127.0.0.1:8001/docs |
| System Health | http://127.0.0.1:8001/health |
| Database Health | http://127.0.0.1:8001/health/databases |
| Neo4j Browser | http://127.0.0.1:7474 |
| InfluxDB UI | http://127.0.0.1:8086 |

## 16. Sample Dataset

| Entity | Records |
|---|---:|
| Users | 20 |
| Cities | 16 |
| Heritage Sites | 25 |
| Providers | 3 |
| Tours | 5 |
| Bookings | 32 |
| Visits | 52 |
| Reviews | 12 |
| Interests | 6 |
| Stay Inventory | 2 |

Total MongoDB demo records: 173.

The dataset contains demonstration records and
synthetic tourism activities.

## 17. Integrated Database Operation

Endpoint:

```text
GET /sites/S001/details
```

This endpoint combines:

- MongoDB: heritage site and city information
- Neo4j: nearby sites and guides
- InfluxDB: visit statistics and average ratings
- Pinecone: semantically similar sites
- Redis: cached integrated responses

## 18. Semantic Search

ATHAR uses multilingual sentence embeddings
with 384 dimensions.

The platform supports semantic search over
heritage descriptions and visitor reviews.

Example:

```text
GET /search?q=Historical%20places&top_k=3
```

## 19. Smart Trip Planner

The planner considers:

- Destination city
- Visitor interests
- Available budget
- Available time
- Number of participants
- Tour capacity
- Historical site popularity
- Semantic similarity

## 20. CRUD and Complex Queries

Database-specific implementation files are provided
inside the databases directory.

| Database | Operations |
|---|---|
| MongoDB | CRUD and aggregation pipelines |
| Neo4j | CRUD and graph traversal |
| InfluxDB | CRUD and time-series aggregation |
| Redis | CRUD, ranking and set intersection |
| Pinecone | Vector CRUD and similarity search |

## 21. Automated Testing

Start the backend before running API tests.

```powershell
python -m tests.api_tests
python -m tests.ai_tests
python -m tests.provider_tests
```

Performance benchmarks:

```powershell
python -m tests.indexing_benchmark
python -m tests.redis_benchmark
python -m tests.api_cache_benchmark
```

The cluster benchmark intentionally interrupts a
MongoDB member and should be run separately
in a controlled demonstration environment.

## 22. Experimental Results

The following results were recorded during local
development and testing.

| Metric | Result |
|---|---|
| Core API Tests | 40/40 passed |
| Semantic Search and Planner Tests | 20/20 passed |
| Database CRUD | 5 database systems |
| Completed Synchronization Tasks | 152 |
| Failed Synchronization Tasks | 0 |
| MongoDB Document Scan Reduction | 84% |
| Redis Database Latency Reduction | 21.97% |
| API Cache MISS Average | 7.4127 ms |
| API Cache HIT Average | 3.9693 ms |
| API Latency Reduction | 46.45% |
| API Speedup | 1.87x |
| MongoDB Failover Trial | 4.12 seconds |

Benchmark results depend on hardware, workload,
network conditions and dataset size.

## 23. System Design Trade-offs

- MongoDB maintains authoritative application records.
- Other databases store specialized representations.
- Data duplication improves specialized query performance.
- Synchronization introduces eventual consistency.
- Redis reduces repeated database reads.
- MongoDB replication improves database availability.
- Partitioning is a future scaling strategy.
- Multiple database systems increase operational complexity.

## 24. Limitations

- This system is an educational prototype.
- MongoDB replica members run on a single host.
- MongoDB authentication is not enabled in the local
  demonstration configuration.
- Pinecone requires external connectivity.
- Sample tourism records use fixed demonstration dates.
- Future tour and accommodation availability may need
  updating for later demonstrations.
- Provider images illustrate service areas rather than
  actual provider identities or accommodation facilities.
- Fresh-install initialization scripts have been validated
  in preview mode but have not yet been tested end-to-end
  on a separate machine.

## 25. Bonus Features

- Three-node MongoDB replica set
- Multilingual vector search
- Smart trip planner
- Transactional Outbox synchronization
- Performance benchmarks
- Automated API tests
- Bilingual interface

## 26. Stop the Application

Stop the backend and synchronization worker
using Ctrl+C.

Stop the local databases:

```powershell
docker compose down
```

Docker volumes preserve the local database data.

## 27. Image Credits

Heritage images include source, author and
license metadata where available.

Images remain subject to their respective licenses.

## 28. Team Members

NoSQL Database Systems Course

Palestine Polytechnic University

- Marwa Alhawamdeh 
- Reem sulieman
- Alaa awayssa
- Leen al-Hroob


## 29. Project Purpose

Developed for educational purposes as a
NoSQL database integration project.

ATHAR — Discover Palestine, Explore Its Heritage.