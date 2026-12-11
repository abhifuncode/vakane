# -*- coding: utf-8 -*-
"""Section content that varies by practice ("kind"). Each service's own checklist lives in data.py (points)."""

KINDS = {
    "trade": {
        "docs_title": "What we check",
        "benefits": [
            ("Release payment with confidence", "Balance payments are released against an independent report, not a supplier's word."),
            ("Fewer port surprises", "Problems found at the loading point cost a fraction of a rejection at destination."),
            ("Evidence that travels", "Photographs, seal numbers and signed findings settle disputes quickly."),
            ("Impartial findings", "Our fee never depends on whether the cargo passes or fails."),
        ],
        "depends": ["The commodity and the destination's rules", "Number of containers, lots or holds", "Location of the factory, yard or port", "Laboratory tests required"],
        "steps": [
            ("48 h before", "Book", "Share the contract, specification, documents and the place and date of inspection."),
            ("Inspection day", "Inspect & sample", "Our inspector checks the goods, draws samples and supervises loading and sealing."),
            ("24 – 48 h", "Report", "You receive findings with photographs; laboratory results follow where testing is needed."),
            ("Before sailing", "Certificate", "The inspection certificate or report of findings is issued for the buyer, bank or customs."),
        ],
        "faq": [
            ("What happens if {name} finds a problem?", "We report it immediately with photographs so the goods can be reworked, replaced or re-graded before shipping. A re-inspection can be booked once the issue is fixed."),
            ("Can you inspect outside India?", "Yes. Inspections at overseas loading points are arranged through vetted local inspectors working to our procedures and reporting format."),
            ("Do you need to see the shipping documents?", "Yes — the invoice, packing list and contract let us check that what is declared matches what is loaded."),
        ],
    },
    "engineering": {
        "docs_title": "What we cover",
        "benefits": [
            ("An impartial view", "Owners and lenders get facts from engineers who are not part of the project team."),
            ("Problems found early", "Defects caught during construction are far cheaper to fix than after handover."),
            ("Data, not opinion", "Testing, scanning and measurement back every conclusion in the report."),
            ("Decision-ready reports", "Clear findings and priorities you can act on, take to a board or share with a bank."),
        ],
        "depends": ["Size and type of the structure or plant", "Tests and techniques required", "Access and working conditions on site", "Reporting format required by lenders or authorities"],
        "steps": [
            ("Week 1", "Scope", "We review drawings, records and your objective, and agree the inspection and test plan."),
            ("On site", "Inspect & test", "Visual inspection, non-destructive testing, scanning and sampling as planned."),
            ("Laboratory", "Analyse", "Samples are tested at ISO/IEC 17025-accredited partner laboratories."),
            ("Report", "Recommend", "Findings, test results and prioritised recommendations in one report."),
        ],
        "faq": [
            ("Will {name} disturb operations?", "Most non-destructive techniques are quick and quiet. We plan work with your site team to avoid peak hours and safety-critical areas."),
            ("Who carries out the laboratory testing?", "Samples go to ISO/IEC 17025-accredited partner laboratories, and the results are included in our report."),
            ("Can you report to our lender's format?", "Yes. We regularly prepare progress and condition reports in the format a bank or funding agency requests."),
        ],
    },
    "valuation": {
        "docs_title": "What the report covers",
        "benefits": [
            ("Accepted by authorities", "Reports prepared in the structure customs, banks and courts expect."),
            ("Engineer-led", "Value is based on a physical inspection by engineers who understand the equipment."),
            ("Independent", "No interest in the outcome of the transaction, claim or dispute."),
            ("Fast turnaround", "Site visits scheduled within days, reports soon after."),
        ],
        "depends": ["Type, number and location of the assets", "Purpose of the valuation", "Availability of records and invoices", "Whether the equipment can be seen running"],
        "steps": [
            ("Day 1", "Brief", "Tell us the asset, its location and why the valuation is needed."),
            ("Site visit", "Inspect", "Our engineer identifies, photographs and examines each item, running it where possible."),
            ("Analysis", "Value", "Condition, residual life and market evidence are combined into a defensible value."),
            ("Report", "Certify", "A signed report or certificate in the required format, ready for submission."),
        ],
        "faq": [
            ("Can {name} be done without seeing the equipment?", "No. A credible valuation needs a physical inspection; desk-based figures are rarely accepted by customs or banks."),
            ("Can you inspect equipment abroad?", "Yes. For machinery being exported to India we arrange the inspection where the equipment currently stands."),
            ("What do you need from us?", "Equipment lists, invoices or purchase records where available, photographs and access to the site."),
        ],
    },
    "conformity": {
        "docs_title": "What's included",
        "benefits": [
            ("Clear the border", "The right certificate means fewer holds, re-tests and demurrage charges."),
            ("Buyer confidence", "Independent evidence that the product meets the specification it was ordered to."),
            ("One test programme", "Smart planning lets one set of tests support several markets."),
            ("Lower liability", "Testing to recognised standards reduces recall and claim risk."),
        ],
        "depends": ["The product and its risk category", "The standards or regulations that apply", "Existing test reports you already hold", "Whether a factory audit or notified body is required"],
        "steps": [
            ("Week 1", "Applicability", "We confirm the standards, regulations and route to certification for your product."),
            ("Week 1 – 4", "Test & review", "Testing at accredited laboratories and review of your technical documents."),
            ("As required", "Inspect", "Factory audit, production review or witness inspection of the goods."),
            ("Certificate", "Release", "Conformity certificate or declaration issued for customs and buyers."),
        ],
        "faq": [
            ("Can {name} testing be done in India?", "Often, yes. Many accredited laboratories in India are accepted for international schemes; where testing must be done abroad we manage the samples."),
            ("Will existing test reports be accepted?", "Recent reports from accredited laboratories can often be reused. We review them first to avoid paying for repeat testing."),
            ("How long is the certificate valid?", "It depends on the scheme — from a single shipment to several years with surveillance. We confirm this before you start."),
        ],
    },
    "food": {
        "docs_title": "What we look at",
        "benefits": [
            ("Stay licence-ready", "Find and fix gaps before an official inspection does."),
            ("Protect your brand", "Strong hygiene controls reduce complaints, recalls and bad reviews."),
            ("Win institutional business", "Caterers and suppliers with good audit scores are preferred by large buyers."),
            ("Practical advice", "Auditors who explain what to fix and how — not just what is wrong."),
        ],
        "depends": ["Type and size of the food business", "Number of outlets or sites", "Number of food handlers", "Sampling and laboratory tests required"],
        "steps": [
            ("Day 1", "Schedule", "Share your licence details, locations and preferred dates."),
            ("Audit day", "Audit", "Our auditor inspects premises, practices and records, and draws samples if needed."),
            ("48 h", "Report", "A scored report with photographs and a clear list of corrective actions."),
            ("Follow-up", "Close", "Verification of corrective actions and the next audit scheduled."),
        ],
        "faq": [
            ("How long does a {name} take?", "Most single-site audits are completed within a day. Multi-outlet programmes are scheduled to suit your operations."),
            ("Do you test food samples?", "Yes, where the audit or your programme requires it. Samples are analysed at accredited food-testing laboratories."),
            ("Can audits be unannounced?", "Yes. Many brands prefer unannounced visits for supplier and franchise audits."),
        ],
    },
}
