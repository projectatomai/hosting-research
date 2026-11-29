# Research and acquisition gates

| Area | Evidence to obtain | What it decides |
|---|---|---|
| Utility and power | Twelve months of interval bills, contracted utility capacity and expansion dates, one-line diagrams, generator and UPS maintenance/test records | Usable IT kW after overhead and reserves; power cost under peak demand; whether electrical redundancy shares common failure points |
| Cooling and water | Metered IT and whole-site energy, cooling plant condition and weather envelope, rack density limits, annual water and discharge records | Which services the facility can run without premature retrofit; cost, water use and thermal headroom |
| Carriers and routing | Each fiber entry and physical path to separate meet-me points, carrier contract terms, failover measurement | Whether losing a conduit, provider or facility isolates the service; only then evaluate own ASN and multi-carrier routing |
| Property and contracts | Ownership and liens, environmental and flood exposure, assignable contracts, due permits, insurance, expansion restrictions | Whether the site is feasible at all; require independent qualified review before an offer |
| Recovery and support | Restore from an isolated off-site backup, rehearsed deployment rollback, external availability, staffing and incident-page ownership | Whether people can actually count on the platform; early uptime targets are not public guarantees |

Compare lease, acquire, and build scenarios on the same usable capacity and outage assumptions. Keep web and GPU workloads separate: higher-density GPU racks can change power, cooling and network economics. Calculate total whole-site kWh divided by IT equipment kWh for a consistent measurement interval (PUE); compare water and financial metrics separately. Model total costs inclusive of depreciation/financing, leased or owned capacity, power contracts and demand charges, bandwidth, payroll, spares and renewal. Nothing here approves spending or identifies a site for purchase.

## Primary sources
- [DOE guide to energy-efficient data center design](https://www.energy.gov/cmei/femp/articles/best-practices-guide-energy-efficient-data-center-design): electrical, cooling, airflow, heat reuse and benchmark metrics.
- [DOE metering guide](https://betterbuildingssolutioncenter.energy.gov/resources/data-center-metering-and-resource-guide): evidence-driven energy and cooling decisions.
- [NIST contingency planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final): alternate-site recovery, business impact and testing.
- [ARIN ASN guidance](https://www.arin.net/resources/guide/asn/) and [RPKI](https://www.arin.net/resources/manage/rpki/): Internet routing and origin validation.
- [Let's Encrypt ACME challenges](https://letsencrypt.org/docs/challenge-types/): domain proof and automated certificate renewal.
- [CISA DDoS mitigations](https://www.cisa.gov/sites/default/files/2023-09/TLP%20CLEAR%20-DDOS%20Mitigations%20Guidance_508c.pdf): compare carrier protection against outage impact.

## Contribute
Use the [Jobley data-center project](https://jobley.ai/volunteer/#data-centers-power-and-manufacturing). Contributions here are research and planning, not an offer of employment, an invitation to bid or an operating service.
