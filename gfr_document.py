"""Hardcoded 3-page GFR 2017 Procurement & Tendering Policy reference document."""

from langchain_core.documents import Document

GFR_DOCUMENT_TITLE = "General Financial Rules (GFR 2017) — Public Procurement & Tendering Policy Manual"

GFR_PAGES: list[dict[str, str | int]] = [
    {
        "page": 1,
        "title": "Page 1: Fundamental Principles, Thresholds & Modes of Tendering",
        "content": """GENERAL FINANCIAL RULES (GFR 2017) — PROCUREMENT & TENDERING POLICY MANUAL
PAGE 1 OF 3: FUNDAMENTAL PRINCIPLES, THRESHOLDS & MODES OF TENDERING

1.1 Fundamental Principles of Public Buying (GFR Rule 144)
Every authority delegated with financial powers of procuring goods and services in the public interest shall have the responsibility and accountability to bring efficiency, economy, and transparency in matters relating to public procurement and for fair and equitable treatment of suppliers and promotion of competition in public procurement.
Specifications must be generic, non-restrictive, and based on national/international standards without favouring any specific brand, make, or vendor.

1.2 Mandatory Procurement via Government e-Marketplace (GeM) (GFR Rule 149)
Procurement of common-use Goods and Services available on the Government e-Marketplace (GeM) is mandatory for all Central Government Ministries and Departments.
- Up to ₹25,000: Direct purchase on GeM from any available supplier meeting the requisite quality, specification, and delivery period.
- Above ₹25,000 and up to ₹5,00,000: Through the GeM supplier having the lowest price (L1) among available sellers meeting the criteria (at least three different manufacturers on GeM).
- Above ₹5,00,000: Through the supplier having the lowest price after mandatorily obtaining bids using online bidding or reverse auction tools provided on GeM.

1.3 Direct Purchase Without Quotation (GFR Rule 154)
Purchase of goods up to the value of ₹25,000 (Rupees Twenty-Five Thousand) only on each occasion may be made without inviting quotations or bids, on the basis of a certificate recorded by the competent authority stating that the goods are of requisite quality and at a reasonable price.

1.4 Purchase of Goods by Purchase Committee (GFR Rule 155)
Purchase of goods costing above ₹25,000 and up to ₹2,50,000 (Rupees Two Lakh Fifty Thousand) on each occasion may be made on the recommendations of a duly constituted Local Purchase Committee consisting of three members of an appropriate level. The committee shall survey the market to ascertain the reasonableness of rate, quality, and specifications and record a joint certificate before recommending placement of the order.

1.5 Advertised Tender Enquiry / Open Tender (GFR Rule 161)
Invitation to tenders by advertisement (Open Tender) must be used for procurement of goods of estimated value of ₹25,00,000 (Rupees Twenty-Five Lakh) and above.
- Publication: Mandatory publication on the Central Public Procurement Portal (CPPP) and GeM, as well as the Department's own website.
- Minimum Bid Submission Time: Ordinarily, the minimum time to be allowed for submission of bids should be 3 weeks (21 days) from the date of publication of the tender notice or availability of the bidding document, whichever is later.
- Global Tender Enquiry (GTE): Where the Ministry/Department feels that goods of required quality/specifications are not available in India, a Global Tender Enquiry may be floated. Under GFR Rule 161(iv), no GTE shall be invited for tenders up to ₹200 Crore without prior approval of the Cabinet Secretariat / Department of Expenditure. For GTEs, the minimum bid submission window is 4 weeks (28 days).

1.6 Limited Tender Enquiry (LTE) (GFR Rule 162)
Limited Tender Enquiry may be adopted when the estimated value of the goods to be procured is up to ₹25,00,000 (Rupees Twenty-Five Lakh).
- Copies of the bidding document should be sent directly (and electronically via CPPP/e-procurement) to firms borne on the list of registered suppliers. The number of supplier firms in LTE should be more than three (minimum 4 known/registered suppliers).
- LTE for estimated value above ₹25 Lakh may be adopted only in exceptional circumstances with recorded justification and approval of the Competent Authority: (a) the competent authority certifies that the demand is urgent and any additional expenditure involved by not procuring through advertised tender enquiry is justified, or (b) the sources of supply are definitely known and possibility of fresh source(s) beyond those being tapped is remote.
- Sufficient time (normally at least 21 days, or shorter in certified urgency) must be given for submission of bids.

1.7 Two-Bid System & Two-Stage Bidding (GFR Rules 163 & 164)
For purchasing high-value plant, machinery, or complex IT/technical equipment, a Two-Bid System (Technical Bid and Financial Bid in separate sealed/electronic covers) shall be followed. Technical bids are evaluated first by a Technical Evaluation Committee; Financial bids of only technically qualified bidders are opened. For highly complex procurements where specifications cannot be finalized upfront, Two-Stage Bidding (Rule 164) may be used: Stage 1 invites unpriced technical proposals for discussion, followed by Stage 2 priced bids against finalized specifications.""",
    },
    {
        "page": 2,
        "title": "Page 2: Bid Security (EMD), Performance Security, Bid Validity & Evaluation",
        "content": """GENERAL FINANCIAL RULES (GFR 2017) — PROCUREMENT & TENDERING POLICY MANUAL
PAGE 2 OF 3: BID SECURITY (EMD), PERFORMANCE SECURITY, BID VALIDITY & EVALUATION

2.1 Bid Security / Earnest Money Deposit (EMD) (GFR Rule 170)
To safeguard against a bidder's withdrawing or altering its bid during the bid validity period in the case of advertised or limited tender enquiry, Bid Security (also known as Earnest Money Deposit / EMD) is to be obtained from the bidders.
- Amount: Bid Security shall ordinarily be between 2% (two percent) and 5% (five percent) of the estimated value of the goods to be procured.
- Acceptable Forms: Account Payee Demand Draft, Fixed Deposit Receipt, Banker's Cheque, or Bank Guarantee (including e-Bank Guarantee) from any Commercial Bank, or payment online in an acceptable form.
- Exemptions from EMD: Micro and Small Enterprises (MSEs) registered with MSME / Udyam Registration, Start-ups recognized by DPIIT (Department for Promotion of Industry and Internal Trade), and Central/State Public Sector Undertakings (PSUs) are exempt from payment of Bid Security.
- Validity & Refund: Bid Security must remain valid for a period of 45 days beyond the final bid validity period. Bid securities of unsuccessful bidders must be returned at the earliest after expiry of the final bid validity and latest on or before the 30th day after the award of the contract.
- Bid Security Declaration: In place of Bid Security, Ministries/Departments may require bidders to sign a Bid Security Declaration accepting that if they withdraw or modify their bids during the period of validity, they will be suspended for the time specified in the tender documents.

2.2 Performance Security (GFR Rule 171)
To ensure due performance of the contract, Performance Security is to be obtained from the successful bidder awarded the contract.
- Amount: Performance Security should be for an amount of 5% to 10% of the value of the contract as specified in the bidding documents (Note: under special government notifications, this may be temporarily calibrated to 3%–5% for non-consultancy/goods contracts).
- Submission Timeline: Must be furnished by the successful bidder within 14 to 21 days after the issue of the Letter of Award (LoA) / Notification of Award.
- Acceptable Forms: Account Payee Demand Draft, Fixed Deposit Receipt from a Commercial Bank, Bank Guarantee (including e-BG) from a Commercial Bank, or online payment.
- Validity & Release: Performance Security must remain valid for a period of 60 days beyond the date of completion of all contractual obligations of the supplier, including warranty obligations. Bid Security (EMD) of the successful bidder shall be refunded upon receipt of the Performance Security.

2.3 Bid Validity Period (GFR Rule 173)
Ordinarily, the bid validity period shall be 90 days from the date of opening of bids for standard tenders, and may be set between 120 and 180 days for complex or turnkey procurements. Any extension of bid validity requires mutual written consent of the bidder and the procuring entity, along with corresponding extension of the Bid Security.

2.4 Late Bids, Single Bid & Negotiation Rules (GFR Rules 173 & 174)
- Late Bids: Late bids (i.e., bids received after the specified date and time for receipt of bids) shall NOT be considered under any circumstances and must be rejected/returned unopened.
- Single Bid in Open Tender: If only a single responsive bid is received against an Advertised Tender Enquiry, the tender should not be automatically cancelled; however, the procuring entity must carefully examine whether: (i) the tender was adequately publicized, (ii) the specifications were not unduly restrictive, and (iii) the quoted prices are reasonable compared to estimated/last purchase prices.
- Post-Tender Negotiations: Post-tender negotiations are strictly discouraged under GFR Rule 173(xviii). Negotiations may be held ONLY in exceptional circumstances with the lowest evaluated responsive bidder (L1) — for example, where the L1 price is unreasonably high, where a cartel formation is suspected, or in single-source/proprietary procurement — and only after recording detailed justification in writing with Competent Authority approval. Counter-offers to L1 are not permitted except in documented exceptional cases.""",
    },
    {
        "page": 3,
        "title": "Page 3: Code of Integrity, Debarment, Liquidated Damages & Record Retention",
        "content": """GENERAL FINANCIAL RULES (GFR 2017) — PROCUREMENT & TENDERING POLICY MANUAL
PAGE 3 OF 3: CODE OF INTEGRITY, DEBARMENT, LIQUIDATED DAMAGES & RECORD RETENTION

3.1 Code of Integrity (GFR Rule 175)
No official of a procuring entity or a bidder shall act in contravention of the codes which includes making offer, solicitation, or acceptance of bribe, reward, or gift, or any material benefit, either directly or indirectly, in exchange for an unfair advantage in the procurement process.
Prohibited practices under the Code of Integrity include:
- Corrupt Practice: Offering, giving, receiving, or soliciting anything of value to influence the action of a public official.
- Fraudulent Practice: Misrepresentation or omission of facts in order to influence a procurement process or the execution of a contract (including submission of forged documents or false credentials).
- Anti-Competitive / Collusive Practice: Bid-rigging, price-fixing, market allocation, or any scheme between two or more bidders designed to establish bid prices at artificial, non-competitive levels.
- Conflict of Interest: Failure to disclose any conflict of interest (such as common ownership, shared directors, or family relationships with procurement officials).

3.2 Integrity Pact (GFR Rule 175(2))
For high-value procurements above ₹10,00,00,000 (Rupees Ten Crore) — or any lower threshold notified by the Ministry/Department in consultation with the Central Vigilance Commission (CVC) — an Integrity Pact must be signed between the procuring entity and all prospective bidders. Independent External Monitors (IEMs) appointed in consultation with CVC oversee compliance with the Integrity Pact.

3.3 Debarment from Bidding (GFR Rule 151)
A bidder shall be debarred if convicted of an offence under the Prevention of Corruption Act, 1988, or the Indian Penal Code or any other law for the time being in force, for causing any loss of life or property or causing a threat to public health as part of execution of a public procurement contract.
- Conviction-based Debarment: Debarment for a period not exceeding 3 years (three years) across all Ministries/Departments (Department of Expenditure order).
- Breach of Code of Integrity / Poor Performance: A procuring entity may debar a bidder (or any of its successors) from participating in any procurement process undertaken by it for a period not exceeding 2 years (two years) if the bidder breaches the Code of Integrity (Rule 175), withdraws/impairs a bid after acceptance, or fails to perform contractual obligations persistently.
- Due Process: No bidder shall be debarred without serving a written Show-Cause Notice and giving a reasonable opportunity of being heard (principles of natural justice).

3.4 Advance Payments & Liquidated Damages (GFR Rule 172 & Contract Management)
- Advance Payments: Ordinarily, payments for services rendered or supplies made should be released only after the supplies have been made or services rendered. However, if advance payment is unavoidable in specific contracts (e.g., machinery fabrication), it shall not exceed:
  (a) 30% of the contract value to private firms (strictly against an unconditional Bank Guarantee of equivalent value), and
  (b) 40% of the contract value to a State or Central Government agency / PSU.
- Liquidated Damages (LD): In case of delay in delivery or completion beyond the stipulated delivery schedule (not attributable to force majeure or buyer delay), Liquidated Damages shall be recovered at the rate of 0.5% (half percent) of the price of the delayed goods/services per week of delay or part thereof, subject to a maximum cap of 10% (ten percent) of the total contract value (or delayed portion).

3.5 Pre-Bid Conference, Corrigenda & Record Retention (GFR Rules 173 & 224)
- Pre-Bid Conference: For complex or high-value tenders, a pre-bid conference should be held within 7 to 10 days from the date of publication of the Notice Inviting Tender (NIT). Clarifications and corrigenda arising from the pre-bid meeting must be published on CPPP/GeM at least 7 days prior to the bid submission deadline (extending the deadline if necessary).
- Record Retention: All procurement files, tender evaluations, comparative statements, LoAs, and contract closure documents must be preserved and retained for a minimum period of 5 years after final completion and closure of the contract (or until final settlement of any pending audit objection, arbitration, or litigation, whichever is later).""",
    },
]


def get_gfr_documents() -> list[Document]:
    """Return the 3-page GFR policy document as LangChain Document objects with page metadata."""
    return [
        Document(
            page_content=str(page["content"]),
            metadata={
                "page": page["page"],
                "title": page["title"],
                "source": GFR_DOCUMENT_TITLE,
            },
        )
        for page in GFR_PAGES
    ]


if __name__ == "__main__":
    from streamlit_app import main

    main()
