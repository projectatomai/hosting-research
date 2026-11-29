# Project ATOM internet hosting and owned data centers

## Decision
Build a first-party hosting service with owned data centers as the long-term capacity base. Prove the hosting software and operations before buying facilities. Leasing space for a pilot is optional, not a replacement for the ownership goal. Expect continued carrier transit, interconnection, domain registrars and public certificate authorities even on ATOM-owned hardware.

## Phase 1: Operate one ATOM site
- Inventory current domains, DNS and mail records, Workers/Pages routes, storage, secrets and uptime. Choose an ATOM-owned, low-risk static site or preview subdomain; leave Glimmer identity and production data on current infrastructure.
- Build reproducible Git-to-host deployments: immutable artifacts, HTTPS and automated certificate renewal, health checks, no-index preview, gradual traffic switch and a tested rollback. Keep registrar DNS and the old origin available during the pilot. Give deployment accounts least privilege, with no production credentials in build logs.
- Establish a 30-day pilot target: 99.9% external availability, recovery to the previous build within 15 minutes in a drill, and tested isolated backups. Track latency, incidents, manual hours, unit cost and capacity. Do not advertise these targets as an SLA.

## Phase 2: Prepare to buy capacity
- Forecast rack density, usable kW, storage and egress separately for web hosting and AI/GPU workloads. Compare a leased pilot rack, buying an operating facility and building a site. Model acquisition price, power and demand charges, utility lead times, cooling upgrades, carrier contracts, staffing, taxes, insurance, reserve capacity and replacement/exit costs. Express cost per usable kW and per service, with optimistic/base/stress cases.
- Diligence gate: verified power and upgrade path, redundant UPS/generator maintenance and fuel, sufficient cooling, physically diverse fiber entries and carrier routes, secure access, fire protection, appropriate location hazards, permits and occupancy, equipment ownership, assignable leases/power/fiber contracts, and independent engineering and legal review. Compare two failure domains for recovery; a second room in the same building is not enough for site loss.
- Do not contact sellers, place offers, order equipment, sign contracts or migrate high-risk production as part of this plan.

## Phase 3: Network and invitation-only hosting
- Start behind qualified upstream carriers with protected origins and DDoS response. Pursue independent IPv6/IPv4 resources, ASN and multi-carrier BGP only when operationally justified, with validated routing policy, RPKI route authorizations, monitoring and staff coverage.
- Offer static sites first, then isolated managed services only after workload, tenant and egress boundaries have been tested. Give users export/restore, scoped credentials, fair resource limits and a support/abuse route. Plan on-call escalation, privacy and retention policy, uptime reporting and incident response before accepting real users.
- Launch gate: tested site-loss recovery in a second failure domain, backup restore, load and tenant isolation checks, measured cost per active site, documented support coverage, and a go/no-go review of the first facility.

## First concrete deliverables
Architecture diagram, inventory and candidate pilot site; cost model with actual quotes only after separately authorized; facility scorecard; one successful restore and rollback exercise. No facilities or production hosting purchased or migrated yet.

References: [Let's Encrypt certificate automation](https://letsencrypt.org/docs/challenge-types/) · [ARIN autonomous system numbers](https://www.arin.net/resources/guide/asn/) · [ARIN RPKI](https://www.arin.net/resources/manage/rpki/) · [CISA DDoS mitigation](https://www.cisa.gov/sites/default/files/2023-09/TLP%20CLEAR%20-DDOS%20Mitigations%20Guidance_508c.pdf).
