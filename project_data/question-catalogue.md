# Second Brain 2.0 question catalogue

Built up to stage pass4: 392 questions in 48 areas.

Applies-when keys: `always` every project; `ui` has a user interface; `pii` handles personal information; `api` exposes APIs; `data` stores data; `reporting` produces reports or analytics; `vendor` depends on third parties; `migration` replaces a system or moves data; `batch` runs scheduled or batch jobs; `ai` uses an AI or ML model; `agents` uses agents that plan and call tools; `payments` moves money or payment messages; `cards` touches payment card data; `fi` runs inside a federally regulated financial institution; `mobile` ships a mobile app; `public` is open to the public internet; `offensive` attacks or tests systems on purpose; `buy` buys or configures a product instead of building; `hardware` owns physical hardware; `content` publishes content; `streaming` processes events or streams.

## BIZ: Business context and goals

Why the project exists and how success is judged. Sources: babok, iso29148, arc42.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| BIZ-01 | What problem or opportunity does this project address, and what happens if nothing is done? | always | brief | The problem in one paragraph, who feels it, evidence it is real, and the cost of doing nothing | babok:Strategy Analysis; arc42:1 | v1 |
| BIZ-02 | Which business or personal goals does it serve, and how will each be measured? | always | brief | Each goal with a measure, a baseline, a target and a date | babok:Strategy Analysis; iso29148:stakeholder requirements | v1 |
| BIZ-03 | What is the current state, and what must the future state look like? | always | brief | A short as-is and to-be description and the gap between them | babok:Strategy Analysis | v1 |
| BIZ-04 | What options were considered, including doing nothing or buying a product, and why this one? | always | adr | At least two options, criteria, the choice and the reason | babok:Strategy Analysis; arc42:4 | v1 |
| BIZ-05 | What are the expected benefits and costs, and when do benefits start? | always | cost-model | Benefits and costs by year or phase, with assumptions stated | babok:Strategy Analysis; finops:Quantify Business Value | v1 |
| BIZ-06 | What fixed constraints apply: budget, deadline, people, technology, policy? | always | brief | Each constraint, its source, and whether it is negotiable | arc42:2; iso29148 | v1 |
| BIZ-07 | What assumptions is the plan relying on, and how will each be checked? | always | risk-log | Assumptions listed with an owner and a check date | babok:Business Analysis Planning and Monitoring | v1 |
| BIZ-08 | What would make the project stop or change direction? | always | risk-log | Kill or pivot criteria tied to measures | babok:Solution Evaluation | v1 |
| BIZ-09 | How does the product make or save money: pricing, subscriptions, in-app purchases, or none? | always | cost-model | Revenue or savings model with price points | walkthrough:P5 | pass2 |

## STK: Stakeholders and decision rights

Who is affected, who decides, who must be consulted. Sources: babok, arc42, csf2.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| STK-01 | Who are the stakeholders, and what does each need from the project? | always | stakeholder-map | Named roles with interest, influence and needs | babok:Business Analysis Planning and Monitoring; arc42:1 | v1 |
| STK-02 | Who approves scope, design, release and risk acceptance? | always | stakeholder-map | A decision-rights table (RACI or similar) | csf2:GV.RR; osfi-b13:1.1 | v1 |
| STK-03 | Who are the end users, operators, administrators and support staff, and how many of each? | always | stakeholder-map | User groups with counts, skills and locations | babok:Elicitation and Collaboration; iso25010:interaction capability | v1 |
| STK-04 | How and how often will stakeholders be consulted and kept informed? | always | stakeholder-map | A communication plan with channels and cadence | babok:Elicitation and Collaboration | v1 |
| STK-05 | Which stakeholders may resist or be harmed, and how is that handled? | always | risk-log | Affected groups, the concern and the response | babok:Strategy Analysis; airmf:MAP 5 | v1 |
| STK-06 | Who owns the system after launch, including budget and on-call? | always | runbook | A named owning team and its responsibilities | osfi-b13:1.1; sre:Being On-Call | v1 |

## SCP: Scope and delivery approach

What is in and out, and how the work is run. Sources: babok, swebok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| SCP-01 | What is in scope for the first release, and what is explicitly out? | always | scope | Lists of in-scope and out-of-scope capabilities | babok:Requirements Analysis and Design Definition; iso29148 | v1 |
| SCP-02 | What is the smallest release that delivers value? | always | release-plan | A minimum release definition and its measure of value | babok:Strategy Analysis | v1 |
| SCP-03 | Which delivery approach fits: iterative, phased, or one release, and why? | always | release-plan | The approach with its reason and cadence | swebok:Software Engineering Process; babok:Business Analysis Planning and Monitoring | v1 |
| SCP-04 | What are the milestones and the gate criteria for each? | always | release-plan | Milestones with dates and pass criteria | swebok:Software Engineering Management; osfi-b13:2.3 | v1 |
| SCP-05 | What dependencies on other teams, projects or vendors exist? | always | risk-log | Each dependency, its owner and its due date | swebok:Software Engineering Management | v1 |
| SCP-06 | How are scope changes requested, assessed and approved? | always | scope | A change-control path with approvers | babok:Requirements Life Cycle Management | v1 |
| SCP-07 | How is effort estimated, and how confident is the estimate? | always | cost-model | Estimate method, range and confidence | swebok:Software Engineering Economics | v1 |

## FR: Functional requirements and business rules

What the system must do. Sources: babok, iso29148, swebok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| FR-01 | What are the main capabilities or user goals the system supports? | always | fr | A list of capabilities or use cases with a short description each | babok:Requirements Analysis and Design Definition; iso29148 | v1 |
| FR-02 | For each capability, what are the main and alternate flows and the error cases? | always | fr | Main, alternate and exception flows per capability | iso29148; swebok:Software Requirements Fundamentals | v1 |
| FR-03 | What business rules, calculations and validations apply? | always | fr | Rules stated testably, with their source and owner | babok:Requirements Analysis and Design Definition | v1 |
| FR-04 | What acceptance criteria prove each requirement is met? | always | test-strategy | Testable criteria for each requirement | iso29148; swebok:Software Testing Fundamentals | v1 |
| FR-05 | How are requirements prioritized, and by whom? | always | scope | A prioritization method (for example MoSCoW) and the result | babok:Requirements Life Cycle Management | v1 |
| FR-06 | How is each requirement traced to a goal, a design element and a test? | always | fr | A traceability matrix or equivalent | babok:Requirements Life Cycle Management; iso29148 | v1 |
| FR-07 | What notifications, alerts or messages does the system send, to whom and when? | always | fr | Each notification with trigger, channel, recipient and content | iso29148 | v1 |
| FR-08 | What search, filter, export or bulk operations are needed? | ui | fr | Each operation with limits and permissions | iso29148 | v1 |
| FR-09 | What audit trail of business actions must the system keep? | always | fr | Which actions are recorded, what fields, how long kept | asvs5:logging; osfi-b13:3.3 | v1 |

## PRC: Business processes and workflows

How work moves through people and systems. Sources: babok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| PRC-01 | Which business processes does the system support or change? | always | process-model | Process names with start and end events | babok:Strategy Analysis | v1 |
| PRC-02 | What are the steps, actors and hand-offs in each process today and after? | always | process-model | As-is and to-be process models | babok:Requirements Analysis and Design Definition | v1 |
| PRC-03 | Where do approvals, maker-checker or segregation of duties apply? | always | process-model | Each control point with who makes and who checks | babok:Requirements Analysis and Design Definition; csf2:PR.AA | v1 |
| PRC-04 | What manual workarounds or exceptions exist, and how are they handled? | always | process-model | Exceptions, their frequency and the handling path | babok:Elicitation and Collaboration | v1 |
| PRC-05 | What service levels or timings does each process have to meet? | always | nfr | Timing targets per process step | babok:Requirements Analysis and Design Definition; sre:Service Level Objectives | v1 |

## UX: Users, interaction and accessibility

How people use the system and whether everyone can. Sources: iso25010, wcag22.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| UX-01 | What are the main user journeys, and which ones matter most? | ui | fr | Ranked journeys with their goal | iso25010:interaction capability | v1 |
| UX-02 | Which devices, browsers, screen sizes and platforms must be supported? | ui | nfr | A support matrix | iso25010:compatibility | v1 |
| UX-03 | What accessibility level is required, and which assistive technologies are tested? | ui | nfr | Target WCAG 2.2 level (normally AA) and the test approach | wcag22:conformance; iso25010:inclusivity | v1 |
| UX-04 | Can every function be used by keyboard alone, and is focus visible? | ui | test-strategy | Keyboard paths tested for all journeys | wcag22:2.1 Keyboard Accessible; wcag22:2.4 Navigable | v1 |
| UX-05 | Do text, images and media have alternatives, and is colour contrast sufficient? | ui | test-strategy | Alternatives and contrast checks for each screen | wcag22:1.1 Text Alternatives; wcag22:1.4 Distinguishable | v1 |
| UX-06 | How are user errors prevented, explained and corrected? | ui | fr | Validation and error-message rules | wcag22:3.3 Input Assistance; iso25010:user error protection | v1 |
| UX-07 | What help, onboarding and guidance do users get? | ui | transition-plan | Help content, onboarding steps and where they live | iso25010:user assistance; iso25010:self-descriptiveness | v1 |
| UX-08 | Are timeouts and time limits adjustable, and is motion or flashing avoided? | ui | nfr | Timeout rules and motion settings | wcag22:2.2 Enough Time; wcag22:2.3 Seizures and Physical Reactions | v1 |
| UX-09 | How will usability be tested with real users before launch? | ui | test-strategy | Usability test plan with participants and tasks | iso25010:interaction capability; babok:Solution Evaluation | v1 |
| UX-10 | Which languages must the system support (for example English and French in Canada), and how are text, formats and translations managed? | ui | fr | Languages, locale formats and translation workflow | walkthrough:P2; wcag22:3.1 Readable | pass1 |

## NFR: Quality attributes

How well the system must work. Sources: iso25010, aws-waf, azure-waf.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| NFR-01 | Which quality attributes matter most for this system, in ranked order? | always | nfr | A ranked quality tree with the reason for the ranking | iso25010; arc42:10 | v1 |
| NFR-02 | What response time is required for each key operation, at what percentile? | always | nfr | Latency targets with percentiles and load conditions | iso25010:performance efficiency; sre:Service Level Objectives | v1 |
| NFR-03 | What throughput and peak load must it handle, now and in three years? | always | nfr | Normal, peak and growth figures with the source of each | iso25010:performance efficiency; aws-waf:performance efficiency | v1 |
| NFR-04 | What availability is required, and when are maintenance windows allowed? | always | slo | An availability target, measurement window and maintenance policy | iso25010:reliability; sre:Embracing Risk | v1 |
| NFR-05 | How must it scale: up, out, or by tenant, and what is the limit? | always | architecture | Scaling dimension, mechanism and tested limit | iso25010:flexibility; twelve-factor:Concurrency | v1 |
| NFR-06 | What resource limits apply: memory, CPU, storage, network, battery? | always | nfr | Resource budgets per component | iso25010:performance efficiency | v1 |
| NFR-07 | Which other systems must it coexist or interoperate with? | always | nfr | Coexistence and interoperability requirements | iso25010:compatibility | v1 |
| NFR-08 | How maintainable must it be: modularity, testability, readability targets? | always | nfr | Maintainability targets and how they are measured | iso25010:maintainability; swebok:Software Maintenance | v1 |
| NFR-09 | How portable or replaceable must each part be, for example cloud or vendor exit? | always | adr | Portability needs and the exit path per component | iso25010:flexibility; osfi-b10:4.3 | v1 |
| NFR-10 | Can the system's failure cause harm to people, money or the environment, and how is it kept safe? | always | risk-log | Hazards, fail-safe behaviour and warnings | iso25010:safety | v1 |
| NFR-11 | How must quality attributes be traded off when they conflict? | always | adr | Stated trade-off rules (for example security over speed) | azure-waf:tradeoffs; arc42:10 | v1 |
| NFR-12 | Which quality scenarios will be used to test each attribute? | always | test-strategy | One or more testable scenarios per top attribute | arc42:10 | v1 |

## ARC: Architecture and design decisions

The shape of the solution and why. Sources: arc42, swebok, aws-waf.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| ARC-01 | What are the system's context and external actors, and where is its boundary? | always | architecture | A context diagram with every external system and user group | arc42:3 | v1 |
| ARC-02 | What is the solution strategy: the few key ideas that shape the design? | always | architecture | Three to five strategy statements tied to goals and qualities | arc42:4 | v1 |
| ARC-03 | What are the main building blocks, and what is each responsible for? | always | architecture | A container or component view with responsibilities | arc42:5; swebok:Software Architecture | v1 |
| ARC-04 | How do the blocks interact at runtime in the key scenarios? | always | architecture | Sequence or flow diagrams for the top scenarios | arc42:6 | v1 |
| ARC-05 | Where does each part run, and how is it deployed? | always | deploy-plan | A deployment view with environments and nodes | arc42:7 | v1 |
| ARC-06 | Which architectural style fits (monolith, services, event-driven, batch, serverless), and why? | always | adr | The chosen style, rejected options and reasons | swebok:Software Architecture; arc42:4 | v1 |
| ARC-07 | Which decisions are significant or hard to reverse, and are they recorded? | always | adr | An ADR per significant decision with context, options and consequences | arc42:9 | v1 |
| ARC-08 | What crosscutting concepts apply everywhere (error handling, logging, configuration, i18n, caching)? | always | architecture | Each concept with its standard approach | arc42:8 | v1 |
| ARC-09 | What can be reused or bought instead of built? | always | adr | Build, buy or reuse per block with reasons | ssdf:PW.4; swebok:Software Engineering Economics | v1 |
| ARC-10 | How is state managed, and which parts must be stateless? | always | architecture | Where state lives and why | twelve-factor:Processes; swebok:Software Design | v1 |
| ARC-11 | How is configuration kept separate from code, per environment? | always | deploy-plan | Config sources, secrets handling and environment differences | twelve-factor:Config | v1 |
| ARC-12 | What known technical debt and architecture risks exist? | always | risk-log | Each risk or debt item with impact and plan | arc42:11 | v1 |
| ARC-13 | What terms does the project use, and what do they mean? | always | glossary | A glossary of domain and technical terms | arc42:12 | v1 |
| ARC-14 | How are dates, times and time zones stored, shown and compared, and how are clocks kept in sync? | always | architecture | Storage format (for example UTC), display rule and clock source | walkthrough:P2 | pass1 |
| ARC-15 | Which character sets and encodings are allowed, and how are unsupported characters handled at each boundary? | always | interface-contract | Allowed character set per interface and conversion rule | walkthrough:P2 | pass1 |

## INT: Integration and interfaces

How the system exchanges data with others. Sources: arc42, dama, swebok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| INT-01 | Which systems does it send data to or receive data from? | always | interface-contract | An interface inventory with direction and owner | arc42:3; dama:Data Integration & Interoperability | v1 |
| INT-02 | For each interface, what is the protocol, format and schema? | always | interface-contract | Protocol, message format, schema and version per interface | dama:Data Integration & Interoperability | v1 |
| INT-03 | Is each exchange synchronous, asynchronous, streaming or batch, and why? | always | adr | Integration style per interface with its reason | swebok:Software Design; arc42:6 | v1 |
| INT-04 | How are retries, timeouts, idempotency and duplicate messages handled? | always | interface-contract | Retry policy, timeout, idempotency key and dedup rule | sre:Addressing Cascading Failures; aws-waf:reliability | v1 |
| INT-05 | What happens when a partner system is slow, down or sends bad data? | always | runbook | Degraded behaviour, queues, circuit breakers and alerts | sre:Handling Overload; iso25010:fault tolerance | v1 |
| INT-06 | How are interfaces versioned and changed without breaking partners? | always | interface-contract | Versioning rule and deprecation process | owasp-api:API9; swebok:Software Maintenance | v1 |
| INT-07 | How are messages ordered, and does ordering matter? | always | interface-contract | Ordering guarantee and how gaps are handled | dama:Data Integration & Interoperability | v1 |
| INT-08 | How are integration partners authenticated and their traffic protected? | always | security-reqs | Authentication method and transport protection per interface | asvs5:communication; csf2:PR.DS | v1 |
| INT-09 | How is end-to-end data flow monitored and reconciled across systems? | always | runbook | Reconciliation checks, counts and alerts | bcbs239:4 Completeness; sre:Monitoring Distributed Systems | v1 |

## API: API design and API security

Interfaces the system exposes as APIs. Sources: owasp-api, asvs5, twelve-factor.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| API-01 | Which APIs does the system expose, to whom, and in what style (REST, GraphQL, gRPC, events)? | api | api-spec | An API inventory with consumers and style | owasp-api:API9; arc42:3 | v1 |
| API-02 | Is there a machine-readable contract (for example OpenAPI) and who owns it? | api | api-spec | Contract file location, owner and review process | owasp-api:API9 | v1 |
| API-03 | How is every request authorized at the object level, so a user cannot reach another user's records? | api | security-reqs | Object ownership checks per endpoint, with tests | owasp-api:API1 | v1 |
| API-04 | How are API clients authenticated, and how are tokens issued, scoped and expired? | api | security-reqs | Auth scheme, token lifetime, scopes and revocation | owasp-api:API2; asvs5:authentication | v1 |
| API-05 | Which fields can each role read or write, so no extra properties leak or get changed? | api | security-reqs | Field-level rules and response filtering | owasp-api:API3 | v1 |
| API-06 | What rate limits, quotas, size limits and timeouts apply? | api | api-spec | Limits per client, per endpoint and per request | owasp-api:API4 | v1 |
| API-07 | Which functions are admin-only, and how is function-level access enforced? | api | security-reqs | Function-to-role mapping and enforcement point | owasp-api:API5 | v1 |
| API-08 | Which business flows could be abused at volume (sign-up, purchase, transfer), and how are they protected? | api | threat-model | Sensitive flows with abuse controls | owasp-api:API6 | v1 |
| API-09 | Does any endpoint fetch a URL supplied by the caller, and how is that restricted? | api | security-reqs | URL allow-lists and network egress rules | owasp-api:API7 | v1 |
| API-10 | How are API servers hardened: headers, CORS, errors, unused methods? | api | security-reqs | A hardening checklist and config review | owasp-api:API8; asvs5:configuration | v1 |
| API-11 | How are all API versions and hosts inventoried, and old ones retired? | api | api-spec | Inventory with environments, versions and retirement dates | owasp-api:API9 | v1 |
| API-12 | How does the system validate and limit trust in data from third-party APIs it calls? | api | security-reqs | Validation, timeouts and TLS checks for outbound calls | owasp-api:API10 | v1 |
| API-13 | How are errors, pagination and long-running operations handled consistently? | api | api-spec | Error model, pagination scheme and async pattern | swebok:Software Design | v1 |
| API-14 | How will consumers discover, test and get support for the API? | api | transition-plan | Docs, sandbox, examples and support channel | owasp-api:API9 | v1 |

## DAT: Data modelling and database

What data exists and how it is stored. Sources: dama, swebok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| DAT-01 | What are the main entities and their relationships? | data | data-model | A conceptual and logical model | dama:Data Modeling & Design | v1 |
| DAT-02 | What are the key identifiers, and how are they generated and kept unique? | data | data-model | Key strategy per entity | dama:Data Modeling & Design | v1 |
| DAT-03 | Which store fits each access pattern: relational, document, key-value, graph, vector, time-series, object? | data | adr | Store choice per data set with the reason | dama:Data Storage & Operations; aws-waf:performance efficiency | v1 |
| DAT-04 | What are the read and write patterns, volumes and growth rates? | data | data-model | Volumes, growth and query patterns per entity | dama:Data Storage & Operations | v1 |
| DAT-05 | What consistency and transaction guarantees are needed? | data | adr | Consistency level per operation and how it is achieved | dama:Data Storage & Operations; sre:Managing Critical State | v1 |
| DAT-06 | How are indexes, partitions and archiving designed for performance? | data | data-model | Index and partition plan, archive rule | dama:Data Storage & Operations | v1 |
| DAT-07 | How is the schema changed safely over time? | data | release-plan | Migration tooling, backward-compatibility rule, rollback | dama:Data Modeling & Design; swebok:Software Configuration Management | v1 |
| DAT-08 | How is data backed up, how often, and how is restore tested? | data | dr-plan | Backup schedule, retention, restore test cadence | dama:Data Storage & Operations; sre:Data Integrity | v1 |
| DAT-09 | How long is each kind of data kept, and how is it deleted or archived? | data | data-governance | A retention schedule with deletion method | dama:Data Storage & Operations; pipeda:5 | v1 |
| DAT-10 | What reference data and code lists are needed, and who maintains them? | data | data-governance | Reference sets with owner and update process | dama:Reference & Master Data | v1 |
| DAT-11 | What happens when an upstream source changes its schema without notice? | data | runbook | Schema-drift detection, quarantine and alerting | walkthrough:P3 | pass1 |
| DAT-12 | How are late-arriving or out-of-order records handled, and is event time separated from processing time? | data | data-model | Event-time model, lateness window and correction rule | walkthrough:P3 | pass1 |
| DAT-13 | How is history backfilled or reprocessed after a bug fix, without double counting? | data | runbook | Backfill procedure and idempotency guarantee | walkthrough:P3 | pass1 |

## DGV: Data governance, quality, metadata and master data

Who owns data and whether it can be trusted. Sources: dama, bcbs239, csf2.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| DGV-01 | Who owns each data set, and who is its steward? | data | data-governance | Owner and steward per data set | dama:Data Governance; bcbs239:1 Governance | v1 |
| DGV-02 | How is each data element classified for sensitivity? | data | data-governance | A classification per element using a stated scheme | dama:Data Security; csf2:ID.AM | v1 |
| DGV-03 | What data quality rules apply (accuracy, completeness, timeliness, validity), and how are they measured? | data | data-governance | Rules, thresholds, measurement and owner | dama:Data Quality; bcbs239:3 Accuracy and Integrity | v1 |
| DGV-04 | Where does each data element come from, and how is lineage recorded? | data | data-governance | Source-to-target lineage | dama:Metadata; bcbs239:2 Data architecture and IT infrastructure | v1 |
| DGV-05 | What metadata (business definitions, technical metadata) is captured, and where? | data | data-governance | A data dictionary and catalogue entry per set | dama:Metadata | v1 |
| DGV-06 | Is there a master or golden record for key entities, and how are conflicts resolved? | data | data-governance | Master source per entity and survivorship rules | dama:Reference & Master Data | v1 |
| DGV-07 | How are data quality issues detected, reported and fixed? | data | runbook | Issue workflow and escalation | dama:Data Quality | v1 |
| DGV-08 | How are documents and unstructured content stored, versioned and found? | data | data-model | Content store, versioning and search approach | dama:Document & Content Management | v1 |

## RPT: Reporting and analytics

What people need to see, measure and decide from data. Sources: dama, bcbs239.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| RPT-01 | Which reports, dashboards or extracts are needed, for whom, and to support which decision? | reporting | report-spec | A report inventory with audience and decision | dama:Data Warehousing & Business Intelligence; bcbs239:9 Clarity and usefulness | v1 |
| RPT-02 | For each report, what measures, dimensions, filters and drill-downs are needed? | reporting | report-spec | Field-level report definitions | dama:Data Warehousing & Business Intelligence | v1 |
| RPT-03 | How fresh must each report's data be, and how often is it produced? | reporting | report-spec | Freshness and frequency per report | bcbs239:5 Timeliness; bcbs239:10 Frequency | v1 |
| RPT-04 | How is report accuracy checked and reconciled to source? | reporting | report-spec | Reconciliation steps and tolerance | bcbs239:7 Accuracy | v1 |
| RPT-05 | Does each report cover everything it claims to, with no missing entities or periods? | reporting | report-spec | Completeness checks and known exclusions | bcbs239:8 Comprehensiveness; bcbs239:4 Completeness | v1 |
| RPT-06 | Who may see each report, and how is it distributed? | reporting | security-reqs | Access rules and distribution list | bcbs239:11 Distribution; csf2:PR.AA | v1 |
| RPT-07 | Can reports be produced on demand or under stress, for new questions? | reporting | nfr | Ad hoc and stress reporting capability | bcbs239:6 Adaptability | v1 |
| RPT-08 | Where are metrics defined once so every report uses the same definition? | reporting | report-spec | A metric catalogue or semantic layer | dama:Metadata; dama:Data Warehousing & Business Intelligence | v1 |
| RPT-09 | What analytics or warehouse structure is needed (star schema, lakehouse layers, marts)? | reporting | data-model | Analytical model and layering | dama:Data Warehousing & Business Intelligence | v1 |
| RPT-10 | Who signs off each regulatory or executive report, and what do they attest to? | reporting | report-spec | Sign-off owner, attestation wording and evidence | walkthrough:P9; bcbs239:1 Governance | pass3 |
| RPT-11 | How is a report corrected and resubmitted after an error is found? | reporting | process-model | Restatement trigger, approval and resubmission steps | walkthrough:P9 | pass3 |
| RPT-12 | Which manual adjustments or spreadsheets sit between the system and the report, and how are they controlled? | reporting | data-governance | Inventory of manual steps with controls | walkthrough:P9; bcbs239:3 Accuracy and Integrity | pass3 |

## SEC: Application security

Protecting the application and its data. Sources: asvs5, csf2, osfi-b13.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| SEC-01 | Which security requirements apply, and which verification level is targeted? | always | security-reqs | A security requirement set and target ASVS level with the reason | asvs5:levels; ssdf:PO.1 | v1 |
| SEC-02 | How is all input validated, and all output encoded for its context? | always | security-reqs | Validation and encoding rules per input and output path | asvs5:encoding and sanitization; owasp-llm:LLM05 | v1 |
| SEC-03 | How are sessions created, protected and ended? | ui | security-reqs | Session lifetime, cookie flags, logout and idle timeout | asvs5:session management | v1 |
| SEC-04 | How are file uploads and downloads handled safely? | ui | security-reqs | Type, size, scanning and storage rules | asvs5:file handling | v1 |
| SEC-05 | How are errors handled so they do not leak internals? | always | security-reqs | Error messages policy and generic responses | asvs5:error handling and logging | v1 |
| SEC-06 | What security events are logged, and how are logs protected from tampering? | always | security-reqs | Event list, log integrity and retention | asvs5:logging; csf2:DE.CM | v1 |
| SEC-07 | Is data protected in transit and at rest, and with what strength? | data | security-reqs | TLS policy and storage encryption per data class | csf2:PR.DS; asvs5:data protection | v1 |
| SEC-08 | How are secure defaults enforced so a fresh install is safe? | always | security-reqs | Default configuration checklist | ssdf:PW.9; csf2:PR.PS | v1 |
| SEC-09 | How are web front-end risks (XSS, CSRF, clickjacking, content security) handled? | ui | security-reqs | Headers, CSP and anti-CSRF approach | asvs5:web frontend security | v1 |
| SEC-10 | Is any data sensitive enough to need masking, tokenization or field-level encryption? | data | data-model | Fields needing protection and the method | csf2:PR.DS; pci-dss:protect stored account data | v1 |

## IAM: Identity and access management

Who can do what. Sources: csf2, asvs5, osfi-b13.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| IAM-01 | How do users and services authenticate, and is multi-factor required? | always | security-reqs | Authentication methods per user type, MFA rule | csf2:PR.AA; asvs5:authentication | v1 |
| IAM-02 | Where do identities come from (own store, SSO, external IdP), and how are accounts provisioned and removed? | always | security-reqs | Identity source and joiner-mover-leaver process | csf2:PR.AA; osfi-b13:3.2 | v1 |
| IAM-03 | What roles and permissions exist, and how is least privilege applied? | always | security-reqs | A role-permission matrix | csf2:PR.AA; asvs5:authorization | v1 |
| IAM-04 | How are privileged and admin accounts controlled and monitored? | always | security-reqs | Privileged access method, approval and logging | osfi-b13:3.2; csf2:PR.AA | v1 |
| IAM-05 | How are service accounts, API keys and machine identities managed? | always | security-reqs | Machine identity inventory, rotation and scope | csf2:PR.AA; owasp-agentic:ASI03 | v1 |
| IAM-06 | How often are access rights reviewed, and by whom? | always | runbook | Review cadence and evidence | csf2:PR.AA; osfi-b13:3.2 | v1 |
| IAM-07 | How are passwords, recovery and account lockout handled? | ui | security-reqs | Password policy, recovery flow and lockout rule | asvs5:authentication | v1 |

## CRY: Cryptography and key management

Algorithms, keys and readiness for quantum-safe migration. Sources: asvs5, csf2, osfi-b13.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| CRY-01 | Which cryptographic algorithms, protocols and key sizes are used, and where? | always | security-reqs | A crypto inventory per component | asvs5:cryptography; osfi-b13:3.2 | v1 |
| CRY-02 | Where are keys generated, stored, rotated and destroyed, and who can use them? | always | security-reqs | Key lifecycle with storage (HSM, KMS, vault) and custody | asvs5:cryptography; csf2:PR.DS | v1 |
| CRY-03 | How are secrets kept out of code, images and logs? | always | security-reqs | Secret store, injection method and scanning | asvs5:secrets; ssdf:PS.1 | v1 |
| CRY-04 | How quickly could an algorithm be swapped if it is weakened (crypto agility)? | always | adr | How algorithms are configured and the swap procedure | osfi-b13:2.1; csf2:ID.RA | v1 |
| CRY-05 | Is any data or signature expected to stay sensitive long enough that quantum-safe protection is needed now? | data | risk-log | Data lifetimes, exposure to harvest-now-decrypt-later, and the migration plan | csf2:ID.RA; osfi-b13:3.1 | v1 |
| CRY-06 | How are certificates issued, renewed and monitored for expiry? | always | runbook | Certificate inventory, issuer, renewal automation, expiry alerts | asvs5:communication; sre:Practical Alerting | v1 |

## THR: Threat modelling and security testing

What could go wrong on purpose, and how it is tested. Sources: csf2, ssdf, atlas.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| THR-01 | What assets, entry points and trust boundaries does the system have? | always | threat-model | An asset list and data-flow diagram with boundaries | ssdf:PW.1; csf2:ID.AM | v1 |
| THR-02 | Who might attack it, and what would they want? | always | threat-model | Threat actors with motive and capability | csf2:ID.RA; atlas:Reconnaissance | v1 |
| THR-03 | What threats apply per component and boundary (for example STRIDE), and what control answers each? | always | threat-model | A threat table with controls and residual risk | ssdf:PW.1; csf2:ID.RA | v1 |
| THR-04 | How and when is the design reviewed against the threat model? | always | threat-model | Review schedule and reviewers | ssdf:PW.2 | v1 |
| THR-05 | Which security tests run: code review, SAST, DAST, dependency scan, pen test? | always | test-strategy | Test types, tools, frequency and pass criteria | ssdf:PW.7; ssdf:PW.8 | v1 |
| THR-06 | What abuse cases and misuse stories should be tested? | always | test-strategy | A list of abuse cases with expected defence | ssdf:PW.8; owasp-api:API6 | v1 |
| THR-07 | Who accepts residual risk, and how is that recorded? | always | risk-log | Risk acceptance with owner and expiry | csf2:GV.RM; osfi-b13:1.3 | v1 |

## SSC: Secure development and supply chain

How code and dependencies are kept trustworthy. Sources: ssdf, csf2, owasp-llm.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| SSC-01 | What secure coding standard and training do developers follow? | always | security-reqs | Named standard and training plan | ssdf:PO.1; ssdf:PW.5; csf2:PR.AT | v1 |
| SSC-02 | How is source code protected from unauthorized change? | always | security-reqs | Repo access, branch protection and signed commits | ssdf:PS.1 | v1 |
| SSC-03 | How are third-party and open-source components selected, inventoried (SBOM) and updated? | always | security-reqs | Selection criteria, SBOM, update cadence | ssdf:PW.4; csf2:GV.SC | v1 |
| SSC-04 | How are build pipelines secured, and builds made reproducible? | always | deploy-plan | Pipeline hardening and build provenance | ssdf:PO.3; ssdf:PO.5; ssdf:PW.6 | v1 |
| SSC-05 | How can anyone verify a release is genuine (signing, checksums)? | always | release-plan | Signing method and verification steps | ssdf:PS.2 | v1 |
| SSC-06 | How are releases archived so a past version can be rebuilt or examined? | always | release-plan | Archive location and retention | ssdf:PS.3 | v1 |
| SSC-07 | How are vulnerabilities found, rated, fixed and root-caused after release? | always | runbook | Intake, severity rating, fix timelines, root-cause review | ssdf:RV.1; ssdf:RV.2; ssdf:RV.3 | v1 |
| SSC-08 | What security checks must pass before code can merge or ship? | always | release-plan | Gate criteria per stage | ssdf:PO.4 | v1 |

## PRV: Privacy

Personal information handled fairly and lawfully. Sources: pipeda, law25, airmf.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| PRV-01 | Does the system collect, use or disclose personal information, and what exactly? | always | privacy-assessment | A personal-data inventory by element | pipeda:2; pipeda:4 | v1 |
| PRV-02 | For what purposes is each element used, and are they stated before collection? | pii | privacy-assessment | Purpose per element and where it is disclosed | pipeda:2 | v1 |
| PRV-03 | What consent is obtained, in what form, and how can it be withdrawn? | pii | privacy-assessment | Consent type, capture point and withdrawal path | pipeda:3 | v1 |
| PRV-04 | Is only the minimum necessary collected? | pii | privacy-assessment | Justification per element, removals made | pipeda:4 | v1 |
| PRV-05 | How long is personal information kept, and is it used or shared only for stated purposes? | pii | privacy-assessment | Retention and disclosure rules | pipeda:5 | v1 |
| PRV-06 | How is accuracy kept, and how do individuals see and correct their data? | pii | fr | Access and correction process with timelines | pipeda:6; pipeda:9 | v1 |
| PRV-07 | Who is accountable for privacy, and how are complaints handled? | pii | privacy-assessment | Privacy officer and complaint path | pipeda:1; pipeda:10 | v1 |
| PRV-08 | Is the privacy policy public and accurate for this system? | pii | transition-plan | Policy text and publication point | pipeda:8 | v1 |
| PRV-09 | Is a privacy impact assessment required (for example under Quebec Law 25), and has it been done? | pii | privacy-assessment | PIA trigger check and the completed assessment | law25:privacy impact assessment; pipeda:1 | v1 |
| PRV-10 | Does personal information leave the province or country, and is that permitted and disclosed? | pii | privacy-assessment | Data locations, transfer assessments and disclosures | law25:communication outside Quebec; pipeda:1 | v1 |
| PRV-11 | How are privacy breaches detected, assessed and reported? | pii | ir-plan | Breach assessment criteria and notification steps | pipeda:7; law25:confidentiality incidents | v1 |
| PRV-12 | How can a person delete their account and data, and what must be kept anyway? | pii | fr | Deletion flow, timelines and retained records with reasons | walkthrough:P5; pipeda:5 | pass2 |
| PRV-13 | Could children or minors use the system, and what extra protections apply? | pii | privacy-assessment | Age assumptions, checks and protections | walkthrough:P5 | pass2 |

## INF: Infrastructure, hosting and deployment

Where and how the system runs. Sources: aws-waf, azure-waf, twelve-factor, osfi-b13.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| INF-01 | Where will it run: on-premises, home lab, public cloud, employer platform, SaaS, and in which regions? | always | deploy-plan | Hosting choice, regions and the reason | aws-waf; osfi-b13:2.1 | v1 |
| INF-02 | How many environments are needed, and how close are they to production? | always | deploy-plan | Environment list with purpose and parity gaps | twelve-factor:Dev/prod parity | v1 |
| INF-03 | How is infrastructure defined and changed (by hand, scripts, infrastructure as code)? | always | deploy-plan | IaC tooling and change process | aws-waf:operational excellence; osfi-b13:2.5 | v1 |
| INF-04 | How is the network segmented, and what is exposed to the internet? | always | security-reqs | Network zones, ingress points and firewall rules | csf2:PR.IR; osfi-b13:3.2 | v1 |
| INF-05 | How are hosts, containers and platforms hardened and patched? | always | runbook | Baseline images, patch cadence and exceptions | csf2:PR.PS; osfi-b13:2.6 | v1 |
| INF-06 | How are build, release and run kept separate, and how are deployments rolled back? | always | release-plan | Deployment method, rollback steps and tested rollback time | twelve-factor:Build, release, run; sre:Release Engineering | v1 |
| INF-07 | Are backing services (databases, queues, caches) treated as swappable attached resources? | always | architecture | Backing service list and how each is attached | twelve-factor:Backing services | v1 |
| INF-08 | Are processes disposable: fast start, graceful shutdown? | always | nfr | Start and stop targets and shutdown handling | twelve-factor:Disposability | v1 |
| INF-09 | What capacity is provisioned, and how is it planned ahead of demand? | always | deploy-plan | Capacity model and planning cadence | aws-waf:performance efficiency; sre:Handling Overload | v1 |
| INF-10 | Which technology assets (hardware, software, licences) does the system add, and how are they tracked to end of life? | always | deploy-plan | Asset register entries with end-of-support dates | osfi-b13:2.2; csf2:ID.AM | v1 |
| INF-11 | Who holds the domain names and DNS, and how are renewals and DNS changes controlled? | public | runbook | Registrar, renewal dates, DNS provider and change access | walkthrough:P4; csf2:ID.AM | pass1 |

## OPS: Operations and observability

Running the system day to day. Sources: sre, csf2, osfi-b13.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| OPS-01 | What service level indicators and objectives are set, and what is the error budget? | always | slo | SLIs, SLOs and error-budget policy | sre:Service Level Objectives; sre:Embracing Risk | v1 |
| OPS-02 | What logs, metrics and traces are collected, and where are they kept? | always | runbook | Telemetry plan by signal type | sre:Monitoring Distributed Systems; twelve-factor:Logs | v1 |
| OPS-03 | Which alerts page a person, which create tickets, and what are their thresholds? | always | runbook | Alert list with severity, threshold and route | sre:Practical Alerting | v1 |
| OPS-04 | Who is on call, how are they reached, and what is the escalation path? | always | runbook | Rota, contact method and escalation tiers | sre:Being On-Call | v1 |
| OPS-05 | What does the runbook say for the most likely failures? | always | runbook | Step-by-step response for the top failure modes | sre:Effective Troubleshooting; sre:Emergency Response | v1 |
| OPS-06 | Which routine tasks are manual, and which should be automated to cut toil? | always | runbook | Toil list with automation plan | sre:Eliminating Toil; sre:The Evolution of Automation at Google | v1 |
| OPS-07 | How are one-off admin tasks (data fixes, migrations) run safely? | always | runbook | Admin task process with approval and logging | twelve-factor:Admin processes | v1 |
| OPS-08 | How are scheduled jobs run, monitored and recovered if missed? | batch | runbook | Job list with schedule, owner and catch-up rule | sre:Distributed Periodic Scheduling with Cron | v1 |
| OPS-09 | How are service performance and health reported to owners? | always | report-spec | Service reports with cadence and audience | osfi-b13:2.8 | v1 |
| OPS-10 | How are security events monitored and analysed? | always | runbook | Monitoring sources, detection use cases and triage path | csf2:DE.CM; csf2:DE.AE; osfi-b13:3.3 | v1 |

## RES: Resilience, continuity and disaster recovery

Staying within tolerance when things break. Sources: osfi-e21, osfi-b13, csf2, sre.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| RES-01 | Does this system support a critical operation, and what is the tolerance for disruption? | always | dr-plan | Criticality decision and tolerance (outage time, data loss, service level) | osfi-e21:critical operations; osfi-e21:tolerances for disruption | v1 |
| RES-02 | What are the recovery time and recovery point objectives for each component? | always | dr-plan | RTO and RPO per component | osfi-b13:2.9; aws-waf:reliability | v1 |
| RES-03 | What are all the dependencies (people, technology, data, facilities, third parties) of the operation it supports? | always | dr-plan | An end-to-end dependency map | osfi-e21:mapping | v1 |
| RES-04 | What single points of failure exist, and how is each removed or accepted? | always | architecture | SPOF list with mitigation | aws-waf:reliability; sre:Addressing Cascading Failures | v1 |
| RES-05 | What severe but plausible scenarios are tested, and how often? | always | test-strategy | Scenario list, method (tabletop, simulation, live) and cadence | osfi-e21:scenario testing; sre:Testing for Reliability | v1 |
| RES-06 | What is the disaster recovery plan, and when was it last tested? | always | dr-plan | DR procedure, test results and next test date | osfi-b13:2.9; csf2:RC.RP | v1 |
| RES-07 | How does the system degrade gracefully under overload or partial failure? | always | architecture | Load shedding, back-pressure and fallback behaviour | sre:Handling Overload; sre:Addressing Cascading Failures | v1 |
| RES-08 | How is data integrity protected and verified, including after recovery? | data | dr-plan | Integrity checks and post-recovery validation | sre:Data Integrity | v1 |

## INC: Incident response

Handling incidents when they happen. Sources: csf2, osfi-b13, sre.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| INC-01 | What counts as an incident, and how are severities defined? | always | ir-plan | Incident definition and severity levels | csf2:RS.MA; osfi-b13:2.7 | v1 |
| INC-02 | Who leads an incident, and how are roles assigned? | always | ir-plan | Incident commander and role model | sre:Managing Incidents; csf2:RS.MA | v1 |
| INC-03 | How are incidents analysed, contained and mitigated? | always | ir-plan | Analysis and containment steps | csf2:RS.AN; csf2:RS.MI; osfi-b13:3.4 | v1 |
| INC-04 | Who must be told (users, executives, regulators, partners), within what time, and how? | always | ir-plan | Notification matrix with timelines | csf2:RS.CO; csf2:RC.CO | v1 |
| INC-05 | How are postmortems run, and how are actions tracked to closure? | always | ir-plan | Blameless postmortem template and action tracking | sre:Postmortem Culture; sre:Tracking Outages | v1 |
| INC-06 | How are problems (recurring causes) tracked separately from incidents? | always | runbook | Problem records and review cadence | osfi-b13:2.7 | v1 |

## TST: Testing and quality assurance

Proving the system works. Sources: swebok, iso25010, sre.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| TST-01 | What is the overall test strategy: levels, types, environments, automation? | always | test-strategy | Test levels and types with tooling and ownership | swebok:Software Testing Fundamentals | v1 |
| TST-02 | What test data is used, and is production data ever copied (and if so, masked)? | data | test-strategy | Test data source and masking rule | swebok:Software Testing Fundamentals; pipeda:7 | v1 |
| TST-03 | How are performance, load and soak tests run against the NFR targets? | always | test-strategy | Load profiles and pass thresholds | iso25010:performance efficiency; sre:Testing for Reliability | v1 |
| TST-04 | How is reliability tested, for example by fault injection? | always | test-strategy | Failure tests and expected behaviour | sre:Testing for Reliability; iso25010:reliability | v1 |
| TST-05 | What are the entry and exit criteria for each test phase and for release? | always | release-plan | Criteria per phase | swebok:Software Quality | v1 |
| TST-06 | How are defects logged, prioritized and tracked? | always | test-strategy | Defect workflow and severity definitions | swebok:Software Quality | v1 |
| TST-07 | Who does user acceptance testing and signs it off? | always | test-strategy | UAT participants, scope and sign-off | babok:Solution Evaluation | v1 |
| TST-08 | Is there a regression suite, and does it run on every change? | always | test-strategy | Regression scope and trigger | swebok:Software Testing Fundamentals; sre:Testing for Reliability | v1 |

## CHG: Change, release and configuration management

How changes reach production safely. Sources: osfi-b13, swebok, sre.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| CHG-01 | How are changes requested, assessed, approved and recorded? | always | release-plan | Change process with approval levels | osfi-b13:2.5 | v1 |
| CHG-02 | How are releases planned, packaged and communicated? | always | release-plan | Release calendar and release notes approach | osfi-b13:2.5; sre:Release Engineering | v1 |
| CHG-03 | How are canary, staged or feature-flag rollouts used? | always | release-plan | Rollout strategy and promotion criteria | sre:Reliable Product Launches at Scale | v1 |
| CHG-04 | How is configuration versioned and drift detected? | always | deploy-plan | Config repo and drift checks | swebok:Software Configuration Management; csf2:PR.PS | v1 |
| CHG-05 | How are emergency changes handled and reviewed afterwards? | always | release-plan | Emergency change path and retrospective review | osfi-b13:2.5 | v1 |
| CHG-06 | What is the launch readiness checklist? | always | release-plan | Checklist covering ops, security, support and rollback | sre:Reliable Product Launches at Scale | v1 |

## CST: Cost and FinOps

What it costs and whether that is worth it. Sources: finops, aws-waf, swebok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| CST-01 | What will it cost to build, in people time and money? | always | cost-model | Build cost with assumptions | swebok:Software Engineering Economics; finops:Planning & Estimating | v1 |
| CST-02 | What will it cost to run each month, by component (compute, storage, network, licences, API calls)? | always | cost-model | Run cost per component with unit prices | finops:Planning & Estimating; aws-waf:cost optimization | v1 |
| CST-03 | How is spend tracked, allocated and reported? | always | cost-model | Tagging, allocation and reporting method | finops:Allocation; finops:Reporting & Analytics | v1 |
| CST-04 | What budget and alerts stop spend from running away? | always | runbook | Budget limits, alerts and anomaly detection | finops:Budgeting; finops:Anomaly Management | v1 |
| CST-05 | What is the unit cost (per user, per transaction, per kickoff), and how does it change with scale? | always | cost-model | Unit cost formula and projection | finops:Unit Economics | v1 |
| CST-06 | Where can cost be cut: rightsizing, reserved rates, cheaper models or tiers? | always | cost-model | Optimization options with savings | finops:Rate Optimization; finops:Usage Optimization | v1 |
| CST-07 | What licences and SaaS subscriptions are needed, and what do their terms limit? | always | vendor-assessment | Licence list with cost and key terms | finops:Licensing & SaaS | v1 |

## SUS: Sustainability

Energy and resource impact. Sources: aws-waf, finops.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| SUS-01 | What is the energy or carbon impact of running the system, and can it be measured? | always | nfr | An estimate or measure of energy use | aws-waf:sustainability; finops:Sustainability | v1 |
| SUS-02 | Which choices (region, hardware, model size, batch timing) would reduce that impact? | always | adr | Options considered with their effect | aws-waf:sustainability | v1 |

## VND: Third-party and vendor risk

Depending on suppliers safely. Sources: osfi-b10, csf2.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| VND-01 | Which third parties (vendors, cloud, SaaS, APIs, contractors) does the system depend on? | vendor | vendor-assessment | A third-party inventory | osfi-b10:2.1; csf2:GV.SC | v1 |
| VND-02 | How critical is each arrangement, and how was that assessed? | vendor | vendor-assessment | Criticality rating with rationale | osfi-b10:2.1-2.2.1 | v1 |
| VND-03 | What due diligence was done (financial, security, continuity, location, concentration)? | vendor | vendor-assessment | Due diligence record per vendor | osfi-b10:2.2.2 | v1 |
| VND-04 | Is there concentration risk on one provider, region or subcontractor? | vendor | vendor-assessment | Concentration analysis and mitigation | osfi-b10:2.2.3 | v1 |
| VND-05 | Which subcontractors does each vendor use, and what notice or rights does the contract give? | vendor | vendor-assessment | Subcontractor list and contract terms | osfi-b10:2.2.4 | v1 |
| VND-06 | Does the contract cover data location, security duties, audit rights, incident notice and continuity testing? | vendor | vendor-assessment | Contract clause checklist | osfi-b10:2.3.1-2.3.4 | v1 |
| VND-07 | How is vendor performance and risk monitored during the arrangement? | vendor | vendor-assessment | Monitoring measures and review cadence | osfi-b10:2.4 | v1 |
| VND-08 | What is the exit plan, and how would data be returned and the service replaced? | vendor | vendor-assessment | Exit triggers, playbook and alternative provider | osfi-b10:2.3.5; osfi-b10:4.3 | v1 |

## CMP: Compliance and regulation

Laws, regulators and standards that apply. Sources: osfi-b13, fintrac, pci-dss, pipeda.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| CMP-01 | Which laws, regulations, guidelines and standards apply, and why? | always | compliance-map | A list of obligations with applicability reasoning | csf2:GV.OC; osfi-b13:1.3 | v1 |
| CMP-02 | For each obligation, what does it require of this system specifically? | always | compliance-map | Obligation-to-requirement mapping | csf2:GV.OC | v1 |
| CMP-03 | What evidence must exist to show compliance, and who keeps it? | always | compliance-map | Evidence list with owner and location | csf2:GV.OV; osfi-b13:1.3 | v1 |
| CMP-04 | Does the system handle anti-money-laundering obligations (reporting, record keeping, risk assessment)? | payments | compliance-map | Relevant FINTRAC duties and how the system supports them | fintrac:compliance program | v1 |
| CMP-05 | Does the system store, process or transmit payment card data, and what is the PCI DSS scope? | cards | compliance-map | Card data flows and scope-reduction choices | pci-dss:scope | v1 |
| CMP-06 | Is the organization federally regulated, and which OSFI guidelines apply to this system? | fi | compliance-map | Applicable OSFI guidelines with sections | osfi-b13; osfi-e21; osfi-b10; osfi-e23 | v1 |
| CMP-07 | What records must be kept, in what form, for how long? | always | data-governance | Record types with retention and format | fintrac:record keeping; pipeda:5 | v1 |
| CMP-08 | What internal policies (employer, client, licence terms) constrain this project? | always | compliance-map | Applicable internal policies and their effect | csf2:GV.PO | v1 |

## GOV: Governance and risk management

How risk is owned and decisions are overseen. Sources: csf2, osfi-b13, airmf.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| GOV-01 | How does this project fit the organization's risk appetite and technology strategy? | always | risk-log | Alignment statement and any exceptions | csf2:GV.RM; osfi-b13:1.2 | v1 |
| GOV-02 | What is the risk register for the project, with owners and responses? | always | risk-log | Risk log with likelihood, impact, owner, response | csf2:GV.RM; osfi-b13:1.3 | v1 |
| GOV-03 | Who oversees the project's risks and results, and how often? | always | stakeholder-map | Oversight forum and cadence | csf2:GV.OV | v1 |
| GOV-04 | How are lessons and improvements captured and acted on? | always | risk-log | Improvement log and review | csf2:ID.IM | v1 |
| GOV-05 | What policies must this system follow, and are any exceptions needed? | always | compliance-map | Policy list and exception requests | csf2:GV.PO | v1 |

## TRN: Transition, adoption and support

Moving from today to live use and keeping it supported. Sources: babok, swebok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| TRN-01 | How will existing data be migrated, validated and reconciled? | migration | transition-plan | Migration approach, validation and reconciliation | dama:Data Integration & Interoperability; babok:Solution Evaluation | v1 |
| TRN-02 | What is the cutover plan, and what is the rollback if it fails? | migration | transition-plan | Cutover runbook with go and no-go criteria | swebok:Software Engineering Operations | v1 |
| TRN-03 | Will old and new systems run in parallel, and for how long? | migration | transition-plan | Parallel-run period and comparison method | babok:Solution Evaluation | v1 |
| TRN-04 | What training and communication do users and support staff need? | always | transition-plan | Training plan and materials | csf2:PR.AT; babok:Solution Evaluation | v1 |
| TRN-05 | How is support organized after launch (levels, hours, tools)? | always | runbook | Support model and service hours | swebok:Software Maintenance; sre:Being On-Call | v1 |
| TRN-06 | How will benefits be measured after launch, and when? | always | brief | Post-launch measurement plan | babok:Solution Evaluation | v1 |
| TRN-07 | How is the old system or process retired? | migration | transition-plan | Decommission steps and data disposal | babok:Solution Evaluation; osfi-e23:decommissioning | v1 |

## DOC: Documentation and knowledge

What must be written down and kept current. Sources: arc42, swebok.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| DOC-01 | Which documents are required (architecture, API, runbooks, user guides), and who keeps each current? | always | transition-plan | Document list with owner and update trigger | arc42; swebok:Software Engineering Professional Practice | v1 |
| DOC-02 | Where is project knowledge stored so a new person can pick it up? | always | transition-plan | Knowledge location and onboarding path | swebok:Software Engineering Professional Practice | v1 |

## AI: AI and machine learning systems

Extra questions when the system uses a model. Sources: airmf, owasp-llm, osfi-e23, atlas.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| AI-01 | What is the AI used for, and what decisions or outputs depend on it? | ai | model-card | Intended use, users and decisions affected | airmf:MAP 1; osfi-e23:design | v1 |
| AI-02 | How is the AI system categorized, and how risky is its use? | ai | model-card | Category and risk rating with factors | airmf:MAP 2; osfi-e23:risk rating | v1 |
| AI-03 | What benchmarks and success measures define good enough, against what baseline? | ai | eval-plan | Metrics, baseline and thresholds | airmf:MAP 3; airmf:MEASURE 1 | v1 |
| AI-04 | Which model and provider are used, and why (capability, cost, data terms, hosting)? | ai | adr | Model choice with alternatives and reasons | airmf:MAP 4; owasp-llm:LLM03 | v1 |
| AI-05 | What data trains, tunes or grounds the model, and is its source, quality and licence known? | ai | model-card | Data sources with provenance, quality and licence | airmf:MAP 4; osfi-e23:data; owasp-llm:LLM04 | v1 |
| AI-06 | How is the system evaluated for accuracy, robustness, bias and safety before release? | ai | eval-plan | Evaluation suite, results and sign-off | airmf:MEASURE 2; osfi-e23:review | v1 |
| AI-07 | Who independently reviews the model, and how often? | ai | model-card | Reviewer, scope and frequency | osfi-e23:review; airmf:GOVERN 2 | v1 |
| AI-08 | How is the model monitored in production for drift, errors and misuse? | ai | runbook | Monitored signals, thresholds and actions | airmf:MEASURE 3; osfi-e23:monitoring | v1 |
| AI-09 | Can outputs be explained to the people affected, to the level they need? | ai | model-card | Explanation method per audience | osfi-e23:explainability; airmf:MEASURE 2 | v1 |
| AI-10 | How is prompt injection, direct and through retrieved content, prevented and detected? | ai | threat-model | Input handling, content labelling, detection and tests | owasp-llm:LLM01 | v1 |
| AI-11 | Could the model reveal sensitive information, its system prompt or training data, and how is that stopped? | ai | threat-model | Data exposure controls and tests | owasp-llm:LLM02; owasp-llm:LLM07 | v1 |
| AI-12 | How are model outputs validated before other code, users or systems act on them? | ai | security-reqs | Output validation, encoding and human checks | owasp-llm:LLM05; owasp-llm:LLM09 | v1 |
| AI-13 | How much autonomy and which permissions does the model have, and are they the minimum? | ai | threat-model | Allowed actions, permission scope and approvals | owasp-llm:LLM06; osfi-e23:autonomy | v1 |
| AI-14 | How are vector stores and embeddings protected from poisoning and cross-tenant leakage? | ai | threat-model | Access control, ingestion checks and isolation | owasp-llm:LLM08 | v1 |
| AI-15 | What stops runaway cost or denial of service from long or repeated requests? | ai | security-reqs | Token caps, rate limits and spend alerts | owasp-llm:LLM10; finops:Anomaly Management | v1 |
| AI-16 | How are impacts on individuals and groups assessed, including fairness? | ai | model-card | Impact assessment and fairness tests | airmf:MAP 5; airmf:GOVERN 3 | v1 |
| AI-17 | Which attack techniques against AI (from MITRE ATLAS) are in scope for testing? | ai | test-strategy | Selected tactics and test cases | atlas:tactics | v1 |
| AI-18 | Is the model in the model inventory, with an owner and a review date? | ai | model-card | Inventory entry fields completed | osfi-e23:inventory | v1 |
| AI-19 | How is the model or prompt version changed, tested and rolled back? | ai | release-plan | Versioning, regression evals and rollback | osfi-e23:deployment; airmf:MANAGE 4 | v1 |
| AI-20 | How will the model be retired, and what depends on it? | ai | transition-plan | Retirement trigger and downstream checks | osfi-e23:decommissioning | v1 |
| AI-21 | How are tests designed when model outputs vary from run to run (repeats, temperature, statistical pass rules)? | ai | eval-plan | Repeat counts, settings and pass thresholds as rates | walkthrough:P1; airmf:MEASURE 1 | pass1 |
| AI-22 | How are training, validation and test data separated, and how is leakage of the answer into the inputs prevented? | ai | eval-plan | Split method, time-based holdout and leakage checks | walkthrough:P6; osfi-e23:data | pass2 |
| AI-23 | When people can override the model, how is the override made, recorded and fed back? | ai | process-model | Override path, reason codes and review | walkthrough:P6; osfi-e23:monitoring | pass2 |

## AGT: Agentic systems

Extra questions when models plan and act with tools. Sources: owasp-agentic, atlas.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| AGT-01 | What goals can the agent pursue, and how is its goal protected from being hijacked by content it reads? | agents | threat-model | Goal source, allowed changes and hijack tests | owasp-agentic:ASI01 | v1 |
| AGT-02 | Which tools can the agent call, with what arguments, and how is misuse prevented? | agents | security-reqs | Tool allow-list, argument validation and rate limits | owasp-agentic:ASI02 | v1 |
| AGT-03 | Whose identity and privileges does the agent act with, and can it escalate them? | agents | security-reqs | Agent identity, scoped credentials and escalation checks | owasp-agentic:ASI03 | v1 |
| AGT-04 | Which agent frameworks, plugins, MCP servers and models are in the supply chain, and how are they vetted? | agents | security-reqs | Component inventory with vetting and pinning | owasp-agentic:ASI04; ssdf:PW.4 | v1 |
| AGT-05 | Can the agent run code, and if so in what sandbox? | agents | security-reqs | Sandbox design and escape tests | owasp-agentic:ASI05 | v1 |
| AGT-06 | How are the agent's memory and context protected from poisoning, and how long is memory kept? | agents | threat-model | Memory write rules, validation and expiry | owasp-agentic:ASI06 | v1 |
| AGT-07 | How do agents talk to each other, and is that channel authenticated and checked? | agents | security-reqs | Inter-agent protocol, authentication and message validation | owasp-agentic:ASI07 | v1 |
| AGT-08 | How is one agent's failure stopped from cascading through others? | agents | architecture | Circuit breakers, limits and isolation | owasp-agentic:ASI08; sre:Addressing Cascading Failures | v1 |
| AGT-09 | How are people protected from over-trusting the agent, and which actions need their confirmation? | agents | fr | Human-in-the-loop points and how outputs are presented | owasp-agentic:ASI09 | v1 |
| AGT-10 | How would a rogue or compromised agent be detected and stopped? | agents | runbook | Kill switch, anomaly signals and containment | owasp-agentic:ASI10 | v1 |
| AGT-11 | What stop conditions end a run (budget, steps, time, confidence)? | agents | fr | Stop rules and what happens on stop | owasp-llm:LLM10; owasp-agentic:ASI08 | v1 |

## PAY: Payments and financial messaging

Extra questions when money moves. Sources: osfi-e21, fintrac, pci-dss.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| PAY-01 | Which payment rails and message standards are in scope, and which versions? | payments | interface-contract | Rails, message types and version per interface | osfi-e21:mapping | v1 |
| PAY-02 | Which payment flows are critical operations, and what is their tolerance for disruption? | payments | dr-plan | Critical flows and tolerances | osfi-e21:critical operations | v1 |
| PAY-03 | How are payment messages validated against scheme rules before sending? | payments | fr | Validation rules and rejection handling | osfi-e21:mapping | v1 |
| PAY-04 | How are sanctions and fraud screening performed, and what happens on a hit? | payments | fr | Screening points, hit workflow and timing | fintrac:compliance program | v1 |
| PAY-05 | How are messages tampering-protected and non-repudiable end to end? | payments | security-reqs | Signing, integrity checks and audit | csf2:PR.DS | v1 |
| PAY-06 | Which cut-off times, value dates and business-day calendars (holidays, time zones) apply? | payments | fr | Cut-offs per rail, calendar source and holiday handling | walkthrough:P2 | pass1 |
| PAY-07 | When messages are translated between formats (for example MT and MX), what data can be lost or truncated, and how is that handled? | payments | interface-contract | A field mapping with truncation rules and alerts on loss | walkthrough:P2 | pass1 |
| PAY-08 | How are payment exceptions handled: returns, rejects, recalls, cancellations and investigations? | payments | process-model | Exception types with flows, timings and owners | walkthrough:P2 | pass1 |
| PAY-09 | Which scheme-mandated security programmes apply (for example the SWIFT Customer Security Programme), and how is attestation kept current? | payments | compliance-map | Applicable programme controls and attestation cycle | walkthrough:P2 | pass1 |

## OFF: Offensive and adversarial testing

Extra questions when the project attacks or red-teams systems on purpose. Sources: walkthrough, atlas, owasp-agentic.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| OFF-01 | Who has authorized the testing in writing, and what are the rules of engagement (targets, techniques, times, stop rules)? | offensive | security-reqs | Signed authorization, scope, allowed techniques, contacts and stop conditions | walkthrough:P1 | pass1 |
| OFF-02 | How is the test target isolated so attacks never reach production systems, real data or real counterparties? | offensive | deploy-plan | Isolated environment, network blocks and synthetic data only | walkthrough:P1 | pass1 |
| OFF-03 | How are findings and attack payloads stored, shared and disclosed, given that they are sensitive? | offensive | security-reqs | Finding storage, access, disclosure path and retention | walkthrough:P1; ssdf:RV.1 | pass1 |
| OFF-04 | What severity rubric rates findings, so results are comparable across runs? | offensive | report-spec | A rubric (likelihood, impact, exploitability) with examples | walkthrough:P1; csf2:ID.RA | pass1 |
| OFF-05 | How is each attack run made reproducible (model version, prompts, seeds, tool state)? | offensive | test-strategy | Run manifest fields and storage | walkthrough:P1 | pass1 |

## LEG: Legal, licensing and intellectual property

Who owns what, and what may be published. Sources: walkthrough, csf2.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| LEG-01 | Who owns the code, data and content the project produces, and may any of it be published (for example, nothing from an employer)? | always | compliance-map | Ownership statement and a publication review rule | walkthrough:P3; csf2:GV.PO | pass1 |
| LEG-02 | Which licences apply to the code, models, data, images and text the project uses, and are their terms met? | always | compliance-map | Licence inventory with obligations (attribution, share-alike, non-commercial) | walkthrough:P4; ssdf:PW.4 | pass1 |
| LEG-03 | If the project is published, which licence does it carry, and what terms of use or disclaimers are needed? | public | compliance-map | Chosen licence, terms of use and disclaimer text | walkthrough:P3; walkthrough:P4 | pass1 |

## CNT: Content and publishing

Extra questions when the project publishes content to readers. Sources: walkthrough, wcag22.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| CNT-01 | How is content written, reviewed and published, and who approves it? | content | process-model | Authoring-to-publish workflow with roles | walkthrough:P4 | pass1 |
| CNT-02 | How is each factual claim sourced, and how often is content checked for accuracy and staleness? | content | process-model | Citation rule, review cadence and staleness trigger | walkthrough:P4 | pass1 |
| CNT-03 | How will readers find the content (search engines, structured data, social sharing)? | content | fr | SEO plan, metadata and sharing previews | walkthrough:P4 | pass1 |
| CNT-04 | How are broken links and missing assets found and fixed? | content | runbook | Link-check schedule and fix process | walkthrough:P4 | pass1 |

## MOB: Mobile apps

Extra questions when the project ships a mobile app. Sources: walkthrough, asvs5.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| MOB-01 | Which app store policies and review steps apply, and what could cause rejection? | mobile | release-plan | Store policy checklist and review lead time | walkthrough:P5 | pass2 |
| MOB-02 | What must work offline, and how are sync conflicts resolved when the device reconnects? | mobile | fr | Offline capabilities and conflict rules | walkthrough:P5 | pass2 |
| MOB-03 | How is data protected on the device (secure storage, rooted or jailbroken devices, screenshots, backups)? | mobile | security-reqs | On-device storage rules and device-integrity checks | walkthrough:P5; asvs5:data protection | pass2 |
| MOB-04 | What is the minimum supported app version, and how are users made to update when needed? | mobile | release-plan | Version policy and forced-update mechanism | walkthrough:P5 | pass2 |

## HW: Physical hardware and facilities

Extra questions when the project owns physical machines. Sources: walkthrough, csf2, osfi-b13.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| HW-01 | What power, cooling and battery backup do the machines need, and what happens in a power cut? | hardware | dr-plan | Power draw, UPS runtime, shutdown and restart order | walkthrough:P7; csf2:PR.IR | pass2 |
| HW-02 | Who can physically reach the hardware, and how are disks handled when they fail or are retired? | hardware | security-reqs | Physical access rule and disk disposal method | walkthrough:P7; csf2:PR.DS | pass2 |
| HW-03 | Which spare parts and replacement times are planned for components that fail? | hardware | dr-plan | Spares list and replacement plan | walkthrough:P7; osfi-b13:2.2 | pass2 |

## BUY: Buying and configuring products

Extra questions when a product is bought or configured instead of built. Sources: walkthrough, osfi-b10.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| BUY-01 | Which needs are met by configuration, and which need customization, and will customizations survive vendor upgrades? | buy | adr | Fit-gap list with configure or customize per need and upgrade impact | walkthrough:P8 | pass3 |
| BUY-02 | How do the vendor's release cadence and roadmap affect the project, and who tests each vendor release? | buy | release-plan | Vendor release calendar and regression plan | walkthrough:P8; osfi-b10:2.4 | pass3 |


## MSG: Messaging, queues and event streaming

Extra questions when systems talk through queues or streams, for example MQ, Kafka or an event bus. Sources: sre, dama, walkthrough.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| MSG-01 | Which queues, topics and channels exist, who owns each, and what flows through it? | streaming | interface-contract | A queue and topic inventory with owner, producer, consumer and message type | walkthrough:P10; dama:Data Integration & Interoperability | pass4 |
| MSG-02 | What delivery guarantee applies per flow: at-most-once, at-least-once or exactly-once, and how is duplication detected? | streaming | interface-contract | Guarantee per flow, idempotency key and dedup window | sre:Data Integrity; walkthrough:P10 | pass4 |
| MSG-03 | What is the message format, schema registry and compatibility rule, and how are breaking changes rolled out? | streaming | interface-contract | Schema per message type, compatibility mode and consumer upgrade order | dama:Metadata; walkthrough:P10 | pass4 |
| MSG-04 | How are ordering, partitioning and consumer groups designed, and what breaks if order is lost? | streaming | architecture | Partition key, ordering scope and consumer scaling limit | walkthrough:P10 | pass4 |
| MSG-05 | What happens to poison messages and messages that fail validation: dead-letter queue, parking, replay? | streaming | runbook | Dead-letter handling, alert threshold and replay procedure with approval | sre:Effective Troubleshooting; walkthrough:P10 | pass4 |
| MSG-06 | How deep can queues grow before it is an incident, and who is alerted at what depth and age? | streaming | runbook | Depth and oldest-message-age thresholds per queue with routing | sre:Practical Alerting; walkthrough:P10 | pass4 |
| MSG-07 | How are messages traced end to end across channels, gateways and engines, with one correlation ID? | streaming | runbook | Correlation ID standard, where it is logged and how a single payment is followed | sre:Monitoring Distributed Systems; walkthrough:P10 | pass4 |
| MSG-08 | How are channel security, TLS, certificates and queue-level authorization managed per partner? | streaming | security-reqs | Per-channel authentication, authorization and certificate renewal | csf2:PR.DS; walkthrough:P10 | pass4 |
| MSG-09 | How is back-pressure handled when consumers are slower than producers, and what is shed first? | streaming | architecture | Back-pressure mechanism, load-shedding order and producer behaviour | sre:Handling Overload; walkthrough:P10 | pass4 |
| MSG-10 | How long are messages retained, can they be replayed, and what does replay do to downstream state? | streaming | dr-plan | Retention per topic, replay procedure and idempotency proof | sre:Data Integrity; walkthrough:P10 | pass4 |

## DBX: Database operations, deep

Extra questions when the database is the heart of the system, beyond DAT. Sources: dama, sre, walkthrough.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| DBX-01 | What isolation level does each transaction need, and which anomalies (dirty read, lost update, phantom) are acceptable where? | data | data-model | Isolation per use case with the anomaly analysis | dama:Data Storage & Operations; walkthrough:P11 | pass4 |
| DBX-02 | How are deadlocks and lock waits detected, logged, alerted and resolved, and which transactions are chosen as victims? | data | runbook | Deadlock detection, victim rule, alert and the top offending queries | sre:Effective Troubleshooting; walkthrough:P11 | pass4 |
| DBX-03 | How is connection pooling sized per application instance, and what happens when the pool is exhausted? | data | architecture | Pool size maths against database connection limit, timeout and queueing behaviour | walkthrough:P11 | pass4 |
| DBX-04 | Which queries are the top consumers, how are execution plans reviewed, and what stops a bad plan reaching production? | data | runbook | Query performance baseline, plan review gate and index change process | dama:Data Storage & Operations; walkthrough:P11 | pass4 |
| DBX-05 | How are statistics, index maintenance, vacuum or reorganization scheduled so they never collide with peak or batch? | data | runbook | Maintenance windows, duration and the collision rule | walkthrough:P11 | pass4 |
| DBX-06 | What replication topology is used, what is the measured lag, and what data loss is possible on failover? | data | dr-plan | Topology, lag measure, failover data-loss statement and split-brain protection | sre:Data Integrity; walkthrough:P11 | pass4 |
| DBX-07 | How are database accounts separated: application, reporting, admin, break-glass, and who reviews them? | data | security-reqs | Account inventory, privilege per account and review cadence | csf2:PR.AA; walkthrough:P11 | pass4 |
| DBX-08 | Is row-level or column-level security needed, and how is it tested so one tenant or branch cannot see another's rows? | data | security-reqs | Row and column rules with negative tests | csf2:PR.DS; walkthrough:P11 | pass4 |
| DBX-09 | How are database changes deployed with the application release, and how is a failed migration rolled back with data intact? | data | release-plan | Expand-and-contract pattern, migration order and rollback proof | swebok:Software Configuration Management; walkthrough:P11 | pass4 |
| DBX-10 | What capacity triggers action: storage growth, table bloat, log volume, and how far ahead is growth forecast? | data | deploy-plan | Capacity thresholds, forecast method and procurement lead time | sre:Handling Overload; walkthrough:P11 | pass4 |
| DBX-11 | How is a point-in-time restore done and timed, and when was it last proven end to end? | data | dr-plan | Restore procedure, measured time and last test evidence | sre:Data Integrity; walkthrough:P11 | pass4 |
| DBX-12 | Which data must never be updated or deleted in place (ledger, audit, payment state), and how is immutability enforced? | data | data-model | Immutable tables, append-only rule and tamper detection | bcbs239:3 Accuracy and Integrity; walkthrough:P11 | pass4 |

## PQC: Post-quantum cryptography migration

Extra questions when quantum-safe migration is in scope, beyond CRY. Sources: csf2, osfi-b13, walkthrough.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| PQC-01 | Where is cryptography used across the estate, and is there a cryptographic bill of materials (CBOM)? | always | security-reqs | Crypto inventory by system, algorithm, key size, owner and data protected | csf2:ID.AM; walkthrough:P12 | pass4 |
| PQC-02 | Which data has a secrecy lifetime long enough that harvest-now-decrypt-later is a real exposure today? | data | risk-log | Data classes with required secrecy years against migration timeline | csf2:ID.RA; walkthrough:P12 | pass4 |
| PQC-03 | Which external connections (partners, schemes, vendors) must move to hybrid or post-quantum key exchange, and in what order? | vendor | interface-contract | Connection list with counterparty readiness and sequence | osfi-b10:2.4; walkthrough:P12 | pass4 |
| PQC-04 | How are hybrid key exchanges negotiated, and what happens on downgrade to classical only? | api | security-reqs | Negotiation rule, downgrade detection and logging | csf2:PR.DS; walkthrough:P12 | pass4 |
| PQC-05 | What performance and size impact do larger keys, signatures and handshakes have on latency, MTU, storage and message limits? | always | nfr | Measured impact per interface with headroom | walkthrough:P12 | pass4 |
| PQC-06 | Which certificates, HSMs, libraries and protocols need replacement or upgrade, and what are their vendor dates? | vendor | vendor-assessment | Component list with vendor post-quantum roadmap dates | osfi-b10:2.2.2; walkthrough:P12 | pass4 |
| PQC-07 | How is crypto agility tested, not just claimed: has an algorithm actually been swapped in a test environment? | always | test-strategy | Swap exercise record with time taken and breakages found | csf2:ID.IM; walkthrough:P12 | pass4 |
| PQC-08 | What is the migration deadline driver: regulator, scheme, counterparty or internal policy, and what evidence will be demanded? | fi | compliance-map | Driver, date, evidence expected and owner | osfi-b13:1.3; walkthrough:P12 | pass4 |

## ELC: Elicitation and questioning

How requirements are drawn out of people, beyond FR. Sources: babok, walkthrough.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| ELC-01 | For each requirement, can the Trigger, Rule, Actor, Case and Evidence be named, and what is missing? | always | fr | A TRACE scan per requirement with gaps listed | walkthrough:P13; babok:Elicitation and Collaboration | pass4 |
| ELC-02 | Which requirements came from a document, which from a person, and which are assumed? | always | fr | Source per requirement with confidence | babok:Requirements Life Cycle Management; walkthrough:P13 | pass4 |
| ELC-03 | Where do stakeholders disagree, and how is the disagreement recorded and resolved? | always | stakeholder-map | Conflict log with decision and decider | babok:Elicitation and Collaboration; walkthrough:P13 | pass4 |
| ELC-04 | What examples, counter-examples and boundary cases pin down each rule? | always | fr | Worked examples including the edges | babok:Requirements Analysis and Design Definition; walkthrough:P13 | pass4 |
| ELC-05 | What is the current workaround, and what does it cost in time, money or risk? | always | brief | Workaround description with measured cost | babok:Strategy Analysis; walkthrough:P13 | pass4 |
| ELC-06 | Which questions were asked and not answered, who owns each, and by when? | always | risk-log | Open-question log with owner and date | babok:Business Analysis Planning and Monitoring; walkthrough:P13 | pass4 |
| ELC-07 | How are requirements validated with the people who will live with the result, before build? | always | test-strategy | Validation method, participants and sign-off | babok:Requirements Analysis and Design Definition; walkthrough:P13 | pass4 |
| ELC-08 | What words mean different things to different teams, and where is the agreed definition? | always | glossary | Contested terms with agreed meaning and owner | arc42:12; walkthrough:P13 | pass4 |

## AUD: Audit, assurance and second-line challenge

Proving the system to people who did not build it. Sources: csf2, osfi-b13, walkthrough.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| AUD-01 | Who provides second-line challenge and third-line audit, and what will they ask for? | fi | compliance-map | Assurance providers, scope and expected evidence | osfi-b13:1.1; csf2:GV.OV | pass4 |
| AUD-02 | Which controls are key controls, how is each tested, and how often? | always | compliance-map | Key control list with test method and frequency | csf2:GV.OV; walkthrough:P14 | pass4 |
| AUD-03 | What evidence is produced automatically by the system, and what still depends on screenshots and spreadsheets? | always | compliance-map | Evidence inventory split automated versus manual | csf2:DE.CM; walkthrough:P14 | pass4 |
| AUD-04 | How are audit findings tracked to closure, and what happens when one is overdue? | always | risk-log | Finding log with owner, due date and escalation | csf2:ID.IM; walkthrough:P14 | pass4 |
| AUD-05 | Can any number shown to management or a regulator be reproduced from source data on demand? | reporting | report-spec | Reproduction procedure and last test | bcbs239:7 Accuracy; walkthrough:P14 | pass4 |
| AUD-06 | How are privileged actions and configuration changes made non-repudiable for audit? | always | security-reqs | Immutable audit log design and review | csf2:PR.AA; walkthrough:P14 | pass4 |

## RAG: Knowledge systems and retrieval

Extra questions when the project is a knowledge base or retrieval system, including Second Brain 2.0 itself. Sources: owasp-llm, walkthrough.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| RAG-01 | What sources are ingested, who owns each, and what is explicitly excluded (for example employer-confidential material)? | ai | data-governance | Source inventory with owner, licence and exclusion rule | owasp-llm:LLM04; walkthrough:P15 | pass4 |
| RAG-02 | How is content chunked (by heading, section, fixed size), and how was that choice tested? | ai | architecture | Chunking rule with the test that supports it | walkthrough:P15 | pass4 |
| RAG-03 | Which embedding model and vector store are used, and how is re-embedding handled when the model changes? | ai | adr | Model, dimensions, store and re-index plan | owasp-llm:LLM08; walkthrough:P15 | pass4 |
| RAG-04 | Is retrieval hybrid (vector plus keyword) with reranking, and how are exact terms like message names and codes handled? | ai | architecture | Retrieval pipeline with exact-term behaviour | walkthrough:P15 | pass4 |
| RAG-05 | Does every answer cite its source passage, and what does the system say when nothing relevant is found? | ai | fr | Citation format and the no-answer behaviour | owasp-llm:LLM09; walkthrough:P15 | pass4 |
| RAG-06 | What evaluation set of real questions proves retrieval quality, and what score is good enough? | ai | eval-plan | Question set, expected sources and pass threshold | airmf:MEASURE 1; walkthrough:P15 | pass4 |
| RAG-07 | How are stale, superseded and contradictory notes detected and handled in answers? | ai | data-governance | Freshness metadata, supersession rule and conflict presentation | walkthrough:P15 | pass4 |
| RAG-08 | How is access controlled per source, so one audience never retrieves another audience's material? | ai | security-reqs | Per-source authorization enforced at retrieval, with tests | owasp-llm:LLM08; walkthrough:P15 | pass4 |
| RAG-09 | How are gaps reported: questions the knowledge base cannot answer, logged for filling? | ai | runbook | Gap log, review cadence and how gaps become new content | walkthrough:P15 | pass4 |
| RAG-10 | What metadata (domain, stage, type, confidence, last reviewed) is attached to each chunk? | ai | data-model | Metadata schema and how it filters retrieval | dama:Metadata; walkthrough:P15 | pass4 |

## FRD: Fraud and financial crime controls

Extra questions when the system can be used to steal or launder. Sources: fintrac, csf2, walkthrough.

| ID | Question | Applies | Feeds | Complete answer holds | Sources | Added |
| --- | --- | --- | --- | --- | --- | --- |
| FRD-01 | What fraud types apply (account takeover, authorized push payment, first-party, insider), and which are in scope? | payments | threat-model | Fraud typologies with scope decision | fintrac:compliance program; walkthrough:P16 | pass4 |
| FRD-02 | Which signals and limits stop a suspicious transaction, and what happens to the customer at that moment? | payments | fr | Rules, thresholds, step-up checks and customer message | walkthrough:P16 | pass4 |
| FRD-03 | How are alerts worked: queue, SLA, analyst tools, and feedback into rules? | payments | process-model | Alert workflow with volumes and tuning loop | walkthrough:P16 | pass4 |
| FRD-04 | How are false positives measured, and who owns the trade-off against fraud losses? | payments | report-spec | False-positive rate, loss rate and decision owner | walkthrough:P16 | pass4 |
| FRD-05 | How are mule accounts and money-laundering patterns detected and reported? | payments | compliance-map | Detection scenarios and reporting path | fintrac:reporting; walkthrough:P16 | pass4 |
| FRD-06 | What insider misuse is possible (data access, limit changes, manual payments), and how is it prevented and detected? | always | threat-model | Insider scenarios with preventive and detective controls | csf2:PR.AA; walkthrough:P16 | pass4 |
