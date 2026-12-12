1. *High Level System Design*.

    HLD is the high level architecture or blueprint of software system that define the core components, data flow, communications patterns and scalability without diving into code level.

    - *Core Components :* Services, client,Load     Balancer,   Cache,message Queue,DB.
    - *Data Flow:* strategies how data and requests    flow in data layers like Cache,DB,file systems.
    - *Non Functional goals:* Availability,scalability,security and trade offs

2. *Monolithic Design*

    Monolithic architecture is a style in which app. is created, packed and deployed as a single unified app in one repository and has a single DB.
    All services as tightly couples and run in single process such as auth, payment,notification,user profile
    - Pros :
        1. Easy to start developing and test end to end locally without network hops 
        2.  Faster communication via in memory function instead of slower APIs
        3. easy to deploy and monitor
    - Cons :
        1. SPOF: Single point of failure.Whole system
            will be down due to a minor crash in any feature.
        2. Scaling : if only one module need Higher configuration then need to scale whole app
        3. Hard to develop: as the team and app     grows it will cause merge conflicts and delayed release due to common repository
    - When to Use:
        1. Small Applications or MVPs.
        2. When the product requirements are still evolving
        3.Small developers team.

3. Microservice Architecture

    Its a type of distributed System in which application is break into small independent services like auth ,payment,product,notification etc which can de developed, deployed and scaled independently and communicating over a network.
    ## Core Characteristics:
        a. First point Independent Deployment
        b. Decentralize Data-DB per service
        c. Communication :
            Synchronous (REST / gRPC) and	Asynchronous (Queues / Kafka)
    ## Supporting Components:
        a. *API Gateway*
            For any external client(web/mob) it is the Single Entry Point which routes request to the internal micro services, it handles auth ,rate limiting and SSL.
    
4. Latency
    Latency is the time taken between a request and response.
    *Small parts sums up to cause Latency as*:
        1. Network delays: time taken by data packets traveling in fiber optics or wifi or mobile network between yourn device and server
        2. Computational  time: time taken to run the code and do computations
        3. Database lookups.
    *How to reduce Latency :*
        1. Caching(Redis or Memcached)
        2. CDN
        3. DB Indexing and read replicas.
5. Throughput:
    Throughput is the Volume of task a system can handle per second (Megabits/sec or request/sec)
    *COmmon Metrics:*
        1. RPS or QPS: how many http request or DB queries a system handles/ sec.
        2. TPS(Transactions/sec):, how many complete transaction (upi payment or order checkout) a system completes/sec
        3. Data flow(mbps or gbps): how much raw data flows through the system network,disk or streaming pipeline per second
    *how to improve Throughput*:
        Remove Bottleneck on 3 main layers:
        1. Compute or Server layer:
            a. Horizontal scaling with Load Balancer.
            b. Asynchronous /Non blocking I/O.
        2. Data pr Storage layer:
            a. sharding(Partitioning)
            b. Connection Pool
            c. Read Replicas of db.
            d. In-Memory Caching-Redis/Memcached, read from RAM
        3. Network/Architecture layer:
            a. Kafka/Queue
            b. CDN
            c. Compact Serialization or Compression, use binary format

    *Where Your System Is Slowing Down Best Fix to Boost Throughput*
        1.CPU is maxed out at 100%	:Add more servers (Horizontal Scaling) behind a Load Balancer.
        2. Database reads are overloaded : Add Redis Cache and Read Replicas.
        3. Database writes are overloaded :	Use Batching, Sharding, or buffer writes via Kafka.
        4. Threads are stuck waiting on slow tasks : Move slow tasks to Message Queues and use Async I/O.
    
6. Availability
    Availability is the operational uptime of a system or website or application ,it is proportional to its Fault Tolerance. Example : Collage website on result day or high traffic form filling.
    Monolith system : SPOF(Single point of failure)
    *How Systems Achieve High Availability*
        1. Distributed system
        2. Redundancy - Make copies of server and db
        3. Replication: redundancy + synchronization
        4. Load Balancer
        5. Multi Region Deployment: Keeping backup db in multiple cities
7. Consistency
    when multiple user requesting info from application and all are getting same info then system is consistent but if some user getting different result due to some recent modifications and all the system are not synced then its inconsistent system and this reading is called as Dirty Read.
    Example :Ticket booking having decentralized servers in different regions or Bank deposits should reflect instantly in balance.
    Monolithic System: high Consistency
    Distributed System: requires to implement strategies
    *Factors Improving Consistency*
    1. Increase network bandwidth
    2. Decrease distance between replicas
    3. Stop the read while all system updates.

8. CAP Theorem
    C: Consistency , A :Availability, P: Partition tolerant
    Partition means in D.S when a server is down or lost, means network is partitioned.
    CAP Theorem states that among 3 properties only 2 can we achieved for a system and 3rd will be compromised.
    Bank Services                 : C + P , A compromised
    Social media Post             : A + P , C compromised
    Centralized/Monolithic system : C + A , P compromised

9. *Vertical Scaling*
    
    Increase the hardware of single server like RAM ,Hard Disk, Processor etc.
    
    *Pros* : Easy implementation, less power, easy management
    
    *Cons* : SPOF, Expensive(Quality components),Limit on hardware.

10. *Horizontal Scaling*

    - Adding more independent servers to share the workload behind a Load Balancer.

    - *App/Web Server(Code)* : is duplicated with identical clones
    - *DB server* : divided via Sharding(split writes) or read replicas.
    - *Cache servers* (like Redis or Memcached) are usually divided (sharded/partitioned) across multiple nodes using Consistent Hashing so each server stores a unique slice of keys in RAM

11. *Caching*

    Definition : It is a high speed, temporary storage layer which store the copies of frequently requested data so that the future requests are served faster without hitting the slow Database.

    **Where it lives**:
    1. Phones/Browser storage.
    2. Distributed application cache servers : Redis or Memcached.
    3. CDN : (Content delivery network) : Distributed servers closer to user geographically serving static contents like photo,videos,reels,html,css,js packages
    4. DB buffer cache : Internal RAM inside db engines like Postgres, Mysql.

    **Benefits**
    1. Low latency
    2. Low cost on db 
    3. Reduced DB load: absorb 90% reads on traffic spikes

    **Cache Invalidation and Eviction**
    1. TTL(Time to live): Automatic expiration time on cache key
    2. Delete key : on DB Write delete the key
    3. Eviction Strategies:
        - LRU (Least Recently Used):discard item not used for a long time
        - LFU (Least Frequently used): discard items with low access counts.
        - FIFO (First in First out)
    **Memcached vs Redis**
        Memcached : Simple key value string, ultra fast for objects, multithreaded,
        Redis : Rich data structures(Hashes,string,Sets,list etc) , replication, clustering, and Pub/Sub.

12. *File based DBMS*
    Data stored in form of files, have folder and subfolders.
    **Limitations**
    1. Data Redundancy : Update and delete anomaly causing data inconsistency
    2. Poor security: data breach
    3. slow operations

13.  *RDBMS*
    Definition : It is software. Does operations on relation databases such as CRUD ops.
        Data is stored in tables. Tables are related by Foreign keys.
    **Advantages**
    1. No data redundancy and inconsistency
    2. Searching : Built-in
    3. Data concurrency : A Lock system  locks rows so concurrent users never see partial updates.
    4. Data Integrity : Each Colum has defined data type.

    **Drawbacks**
    1. Rigid Schema
    2. High Cost
    3. Hard Scalability (Horizontal and sharding): , Once Users and Orders are split across 10 different database servers, a single JOIN requires making network calls across multiple machines, gathering rows in application memory, and stitching them together—destroying query latency.
        - Resharding & Rebalancing Data Is Heavy
    
    *How Engineers Scale RDBMS in the Real World*

        Before migrating to NoSQL, companies scale an RDBMS in this exact order:
        1. Indexing & Query Optimization (fix slow queries first)
        2. Vertical Scaling (upgrade to a bigger machine)
        3. Caching (Redis) + Read Replicas (offload 90%+ of read traffic)
        4. Application-Level Sharding / NewSQL (use Vitess for MySQL, Citus for PostgreSQL, or distributed SQL like CockroachDB / Google Spanner)

14. *Redis* 
    (Remote Dictionary Server) is an open-source, in-memory key-value data store that acts as a database, cache, and message broker—delivering sub-millisecond response times because it keeps data in RAM rather than on disk.

15. **NoSQL** (Non Relational DB):
    *Types of NoSql*

    1. Key-Value DB: Key-Value db is generally used for caching.
        Example Redis
    2. Document DB: Brings best of both RDBMS and NoSql. It combines relationship concepts from rdbms and, dynamic schema and horizontal scaling from NoSql.
        Ex MongoDB
    3. Columnar DB : The columns are stored together instead of rows so the aggreagation of this db is fast. It is widely used for data Analysis, ML
        Ex Cassandra
    4. Graph DB : Stores entities and relationship in graph data structure. When data is in form of Graph like Social Media we use this.
        Ex Google Maps, Social Networking websites like linkedin

16. **Normalization & Denormalization**
        *Normalization* : Is the process of dividing a table data into multiple tables to avoid duplicate data and ensure data integrity . 
        *Denormalization*: Its a intentional process to combine multiple tables data into one table with duplicate data to make read queries faster.
        *Trade Off* : Write efficiency and Cleanliness (Normalization) vs Read Speed (denormalization)

17. **Indexing in DB table**
        Indexing creates a separated sorted lookup structure (B-Tree) that maps the index colom with a pointer to the memory location of the primary row containing this Colum.

        Database indexing works like the index at the back of a textbook
        *Put Indexing only in Read Intensive DB, not in write intensive db or table.*

    *The Trade-Off: Why Not Index Every Column?*

    Indexes are not free—every index you add introduces two costs:
    1. *Slower Writes* (INSERT, UPDATE, DELETE): Whenever you insert or modify a row, the database must update the main table and re-sort/rebalance every single index on that table. Too many indexes severely throttle write throughput.
    2. *Extra Disk & RAM Space*: Each index is a separate data structure that consumes SSD storage and competes for space in the database's RAM buffer cache.

    Quick Interview Rule of Thumb

    • Add indexes on PRIMARY KEYs, FOREIGN KEYs, and columns frequently used in WHERE, JOIN, and ORDER BY clauses.
    • Avoid indexes on write-heavy tables with few reads.

18. **Synchronous and Asynchronous communication**
    Synchronous means a sender sends a request and waits (blocks) till receive response and cannot move to another task ,while asynchronous means sender sends a message or request and without waiting moves to another task.

    *Asynchronous communication happens in two main ways*
    1. HTTP api (request + immediate 202 Accepted):
        Client calls API → Server queues the job and replies "Accepted, check back later" → Background worker finishes the job asynchronously.
    2. Service to Service Event Broker:
        In Microservices backend,Instead of Service A calling Service B via API, Service A puts a event into a Message Broker(Kafka,RabbitMQ)

19. **Message Based Communication (RabbitMQ, Kafka, SQS)**
        Message Queues: Asynchronous event-driven communication where producers publish messages to a broker and consumers process them independently.

        *Core Components* - 1. Producer 2. Broker 3. Consumer
        *2 Main Models*:
            1. Point-to-Point : only one worker should do the job.
            2. Publish-Subscribe (Pub/Sub)
        *Key Benefits*
            1. Decoupling: Producer and Consumer dont need to be online at same time.
            2. Services don't need to to know each other's Url, IP and how many instances are running, they only know Broker's address
            3. Handle Traffic Spike : Absorb sudden burst of request and complete at  safe steady pace without crashing
        *Trade Offs*
            1. Eventual Consistency : Data updates at different times milliseconds to seconds rather than happening simultaneously
            2. Operational Complexity: Adds another critical infrastructure component (the broker) to monitor, scale, and secure.
            3. Duplicate Messages : Due to Network Fluctuations, duplicate message or event can put by broker, so the Consumer should be Idempotent.
    **Idempotency** 
        Performing the exact same operation multiple times produces the exact same final state as performing it once
        *How to implement Idempotency*
        1. Idempotent Key (Unique Event Id): uuid()
        2. The consumer must check before processing the Event Id in the Redis or DB table 'processed_events' (with UNIQUE COnstrain), if present skip processing and send back Acknowledgment immediately
    *Dead-Letter-Queue*
        A dedicated separate Queue where a Message automatically moves if failed more than specified Retries.
        - COnsumer(Fails 3x) -> [ Dead Letter Queue ] ──► Alert On-Call Engineer ──► Fix Bug & Replay

20. **client-server communication patterns**
    *Easy Memory Trick*
        Polling = "Anything new? Anything new? Anything new?"
        Push = "I'll tell you when something changes."
        SSE = "Radio 📻" (server talks)
        WebSocket = "Phone Call 📞" (both talk)
        HTTP = "Question → Answer → Done" ✅
    1. Polling :
        A communication method where the client repeatedly asks the server for updates at fixed intervals.
        Ex:
            Refreshing a webpage
            Checking order status every 30 seconds
    2. Long Polling:
        A variation of polling where the server keeps the request open until new data is available, then responds.
        Example: Older chat applications before WebSockets became common.
    3. Push :
        A communication pattern where the server sends updates to the client whenever new data is available, without the client repeatedly asking.
        Example: Mobile notifications, live score updates.

    4. Server Sent event : 
        A technology that allows a server to continuously push data to a client over a single HTTP connection. Communication is one-way (server → client).
        Example: Live cricket scores, stock price feeds.
    5.  WebSocket :
        A protocol that creates a persistent two-way connection between client and server, allowing both sides to send data at any time.
        Example: WhatsApp, multiplayer games, live collaboration.

21. *Session, JWT Token & OAuth*
        **Sessions** 
            Session Authentication stores user state on the server and uses a session ID to identify the user
            *Steps* :
                1. User Login
                2. Server Creates Session
                3. Server Stores Session Data
                     sessions = {
                            "ABC123": {
                                "user_id": 101,
                                "name": "Akash"
                            }
                        }
                4. Server Sends Session ID
                5. Client Sends Session ID with Requests
                6. Server Looks Up Session
            **Pros* *:
                1. Easy to logout
                2. easy to manage sessions
            *Cons* : 
                1. Hard to Scale in distributed servers,session replication needed across servers
                2. Requires server storage
                3. Lookup in memory
                4. Server stores sessions
        **JWT Authentication (JSON Web Token)**
            Its a mechanism of storing user data into a JWT token with secret signature, this allows to verify request without storing user data.
            *Steps*
                1. User login with username/password
                2. server creates token with user data + secret key + expiry time 
                    Signature = Hash(
                        Payload +
                        SecretKey
                    )
                    ->Header.payload.signature
                3. server sends to client, Access token(JWT token) and Refresh Token
                4. client send token with reuquest to server
                5. server decode and checks the signature
                6. Allow response.
            *Pros*
                1. Stateless
                2. easy scalability
                3. Great for APIs
                4. Good with MicroServices                
            *Cons*
                1. hard to revoke token immediately
                2. Token leakage is darngerous until expiry.
        **OAuth**
            OAUth is a **authorization framework** that allows a 3rd Part Application to access limited user data without user credentials.

            Ex : Login with Google,Facebook. Give Consent to View your email, profile.
            Steps : 
                1. App->Google->Login->Allow->Google-> Authorization Code ->App->Google->Access Token ->User data

22. *Forward and Reverse Proxy*
        **Forward Proxy**
            Proxy is the middleman which commnicated between client and server
            Client talks to Proxy and Proxy talk with server
            Server Does not know the client
            Ex:
                Browser/OS Configured Proxy.
                ProxyMesh
        **Reverse Proxy**
            Client does not know the serve or server IP.
            The client never directly reaches the backend servers.
            Ex: 
                Nginx (Reverse Proxy + Load Balancer)
        *Uses*
            ✅ Hide client IP
            ✅ Content filtering
            ✅ Corporate networks
            ✅ Geo restrictions
            ✅ Caching