# Source catalogue

Each entry: purpose, access, the design question it informs, how to cite, official location. Links are the official publisher pages; none was opened when this file was written, so confirm the link and the current edition before relying on it. Full texts are never copied into the repository.

"Cite as" lines are the strongest wording that needs no clause number.

## Industrial control and automation security

### ISA/IEC 62443 series
- **For:** security requirements for industrial automation and control systems: system and component requirements, roles (asset owner, integrator, product supplier), and a secure development lifecycle for suppliers.
- **Access:** paywalled (IEC and ISA); the ISA publishes overviews and some summaries freely.
- **Informs:** writes (authorisation, least privilege, integrity of commands), audit, development process, zones and conduits.
- **Cite as:** "design informed by the IEC 62443 series; no conformity claimed". A claim of a security level or of a certified process needs an assessor.
- **Text:** https://www.isa.org/standards-and-publications/isa-standards/isa-iec-62443-series-of-standards and https://webstore.iec.ch/

### ISA-101 (HMI for process automation)
- **For:** operator interface lifecycle and design: philosophy, style guide, navigation, display hierarchy, use of colour and alarm presentation.
- **Access:** paywalled; ISA summary pages are free. The publisher restricts use of its text in AI tools: keep paraphrase only.
- **Informs:** screens (how process data and state are shown), safety cues that a document must not hide, change control of displays.
- **Cite as:** "display practice aligned with the ISA-101 approach; clauses not verified". Never "compliant".
- **Text:** https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa101

### ISA-5.1 (instrumentation symbols and identification)
- **For:** tag letters (first letter measured variable, succeeding letters function), instrument bubbles, line types for process, signal and software links; the 2024 edition moved the identification and graphic-symbol annexes to technical reports TR5.1.02 and TR5.1.03 (ANSI blog).
- **Access:** paywalled; ISA states its standards may not be put into AI tools. Read: abstracts and a public engineering summary of the letters only.
- **Informs:** tag naming in screens and alarms (`PT`, `FIC`, `LAH`, `XV`), instrument bubbles in mimics.
- **Cite as:** "tag identification in the style of ISA-5.1; letter table not verified clause by clause". No clause numbers.
- **Text:** https://www.isa.org/standards-and-publications/isa-standards/isa-standards-committees/isa5 (confirm the page)

### ISO 10628 and ISO 14617 (process diagram symbols)
- **For:** graphical symbols for chemical and process diagrams (valves, pumps, tanks, exchangers); ISO 10628-2:2012 is an application standard of the ISO 14617 family, reviewed and confirmed 2024 (ISO page).
- **Access:** paywalled; abstract and preview only. Symbols not read.
- **Informs:** the symbol vocabulary of mimics and P&ID imports.
- **Cite as:** "symbols drawn in the style of ISO 10628 / ISO 14617 practice; symbol sheets not checked".
- **Text:** https://www.iso.org/standard/51841.html

### ASME A13.1 (identification of piping systems)
- **For:** colour and legend of physical pipe markers by content (fire-quenching, flammable, toxic and corrosive, combustible, water classes in vendor summaries); the 2023 edition revised its colour section and table (ANSI blog).
- **Access:** paywalled; vendor summaries read, table not read.
- **Informs:** an optional service tint on mimic pipes; it is a physical-marker convention, not an HMI rule, and must not use the reserved alarm hues.
- **Cite as:** "service colours after ASME A13.1 practice as summarised by vendors; table not verified".
- **Text:** https://blog.ansi.org/ansi/identification-piping-systems-asme-a13-1-2023/

### IEC 60073 and IEC 60204-1 (colours of indicators and push buttons)
- **For:** meaning of indicator colours (red emergency or danger, amber abnormal or caution, green normal or safe, white and grey neutral) and the rule to pair colour with other coding; red/green meanings differ in power switchgear.
- **Access:** paywalled; catalogue entries and a vendor guide read.
- **Informs:** panel-like indicators, the regional red/green conflict, start and stop push button colours.
- **Cite as:** "IEC 60073-style meanings as summarised by a vendor; text not verified". The latest edition number was not confirmed.
- **Text:** https://webstore.iec.ch/ (search "IEC 60073")

### ISA-18.2 (alarm management)
- **For:** alarm management lifecycle: philosophy, rationalisation, acknowledgement, shelving and suppression with authorisation, monitoring and change control (aligned with IEC 62682).
- **Access:** paywalled.
- **Informs:** alarms (acknowledge and suppress are privileged and audited actions), AI-authored changes to alarm treatment (human approval), alarm colours and quality cues on screens.
- **Cite as:** "alarm handling aligned with the ISA-18.2 lifecycle ideas; the alarm philosophy belongs to the site".
- **Text:** https://www.isa.org/standards-and-publications/isa-standards (search "ISA-18.2")

### ISA-84 and IEC 61511 (functional safety, process industry)
- **For:** safety instrumented systems: lifecycle, safety integrity levels, separation of safety functions from control.
- **Access:** paywalled.
- **Informs:** the boundary: this software is not a safety function, never a bypass of one, never the only path to a safe state.
- **Cite as:** "outside the safety instrumented function; no safety integrity claim". Safety claims need a licensed functional safety professional.
- **Text:** https://webstore.iec.ch/ (IEC 61511) and https://www.isa.org/standards-and-publications/isa-standards (ISA-84)

## Government guidance (public)

### NIST SP 800-82 (guide to operational technology security)
- **For:** OT and ICS risk, architecture, threats and controls, with an OT view of the 800-53 controls.
- **Access:** public.
- **Informs:** network and gateway design, writes, audit, availability trade-offs.
- **Cite as:** "informed by NIST SP 800-82 (revision named)". Name the revision read.
- **Text:** https://csrc.nist.gov/pubs/sp/800/82/r3/final

### NIST SP 800-53 (security and privacy controls)
- **For:** control catalogue: least privilege, audit and accountability, configuration and change control, identification and authentication.
- **Access:** public.
- **Informs:** write scopes, allow-lists, audit records and their protection, change control of screens and limits.
- **Cite as:** "aligned with the intent of controls in the AC, AU and CM families" only after reading the family; control ids at level A only.
- **Text:** https://csrc.nist.gov/pubs/sp/800/53/r5/upd1/final

### NIST SP 800-92 (log management)
- **For:** planning log generation, storage, protection and analysis.
- **Access:** public.
- **Informs:** audit store, retention, log hygiene, time sources.
- **Cite as:** "log handling informed by NIST SP 800-92".
- **Text:** https://csrc.nist.gov/pubs/sp/800/92/final

### CISA and partner guidance on AI in operational technology
- **For:** principles for using AI with industrial systems: understand risk, limit the role, keep humans in the loop, fail safely, test and monitor.
- **Access:** public.
- **Informs:** AI authoring and AI clients: read-only by default, human approval, no autonomy over writes.
- **Cite as:** by exact title and publication date as shown on the publisher page; never quote from memory.
- **Text:** https://www.cisa.gov/ (search the current title; URL not verified)

## Application and AI security

### OWASP ASVS
- **For:** verifiable web and API security requirements by level.
- **Access:** public.
- **Informs:** web console, input validation, output encoding, logging, access control.
- **Cite as:** "checked against ASVS (version and level named)"; requirement ids only at level A.
- **Text:** https://owasp.org/www-project-application-security-verification-standard/

### OWASP Top 10 for LLM applications
- **For:** risks of LLM applications: prompt injection, insecure output handling, excessive agency, sensitive information disclosure.
- **Access:** public.
- **Informs:** AI authoring, MCP tools, treatment of model text as data, limits on agency.
- **Cite as:** "mitigates the risks named in the OWASP LLM Top 10 (edition named)". The list is renumbered between editions; name the edition.
- **Text:** https://genai.owasp.org/llm-top-10/

### MITRE ATT&CK for ICS
- **For:** knowledge base of adversary tactics and techniques against industrial control systems.
- **Access:** public.
- **Informs:** threat modeling rows, detection and audit content, test scenarios.
- **Cite as:** technique names and ids as shown on the site, at level A only.
- **Text:** https://attack.mitre.org/matrices/ics/

### Model Context Protocol specification: security guidance
- **For:** authorisation, confused deputy, token handling, session and tool-poisoning concerns for MCP servers and clients.
- **Access:** public; versioned.
- **Informs:** the AI-facing tool surface: scopes, no token passthrough, tool results as untrusted data.
- **Cite as:** "against the MCP specification revision (date named)".
- **Text:** https://modelcontextprotocol.io/specification/

## Audit formats

### RFC 8785 (JSON Canonicalization Scheme)
- **For:** one deterministic byte form for JSON, so a hash or signature is reproducible.
- **Access:** public.
- **Informs:** canonical form of records and documents before hashing.
- **Cite as:** "canonical form per RFC 8785" only if the implementation passes its test vectors; otherwise "RFC 8785 style" and list the differences.
- **Text:** https://www.rfc-editor.org/rfc/rfc8785

### Transparency logs
- **For:** append-only Merkle-tree logs with inclusion and consistency proofs (see RFC 9162 for the certificate-transparency design).
- **Access:** public.
- **Informs:** a hash chain detects edits only to someone who holds an earlier head; a transparency log or an external anchor of the head adds proof to a third party.
- **Cite as:** "hash chain, not a transparency log" unless proofs are implemented.
- **Text:** https://www.rfc-editor.org/rfc/rfc9162

### RFC 3161 (trusted timestamp protocol)
- **For:** a timestamp authority signs a hash with a time, proving the data existed then.
- **Access:** public.
- **Informs:** anchoring an audit head in time when the device clock is not trusted.
- **Cite as:** "timestamped by a third party per RFC 3161" only when a token was actually obtained.
- **Text:** https://www.rfc-editor.org/rfc/rfc3161
