"""
Generate a sample pitch deck PDF for testing the crew.
Run: python sample_decks/generate_sample.py
"""
import sys
import os

def generate_sample_deck():
    """Create a realistic sample pitch deck as a text file (for testing without PyMuPDF)."""
    
    content = """
================================================================================
FLEETSYNC AI — SERIES A PITCH DECK
Autonomous Fleet Intelligence for Commercial Logistics
================================================================================

SLIDE 1: COMPANY OVERVIEW
--------------------------------------------------------------------------------
FleetSync AI transforms commercial fleet operations through real-time AI-powered
dispatch, predictive maintenance, and autonomous route optimization.

Founded: 2022 | HQ: Dallas, TX | Stage: Series A
Founders: Priya Sharma (ex-Uber ATG, Stanford CS PhD) & Marcus Webb (ex-Tesla Autopilot)

================================================================================
SLIDE 2: THE PROBLEM
--------------------------------------------------------------------------------
Commercial fleet operators (trucking, last-mile delivery, field service) lose
$340B annually from:

• Inefficient routing: Dispatchers use 20-year-old software; 23% empty miles
• Unplanned downtime: Reactive maintenance costs 3x more than predictive
• Driver shortage: 80,000 driver gap in the US; no intelligent scheduling tools
• Compliance burden: FMCSA ELD mandates create administrative overhead

Current solutions (Samsara, Verizon Connect) collect data but don't act on it.

================================================================================
SLIDE 3: OUR SOLUTION
--------------------------------------------------------------------------------
FleetSync AI is the first fleet OS that moves from data collection to autonomous action.

Three core modules:
1. DISPATCH AI — ML-powered real-time dispatch with 94% on-time delivery rate
2. PREDICT — Sensor fusion + LLM diagnostics; catches failures 14 days early  
3. COMPLY — Automated FMCSA/DOT compliance; saves 6hrs/driver/week

Built on: Proprietary graph neural network for route optimization
Data moat: 2.3B miles of anonymized driving data from pilot fleets
Patent pending: US Patent App 18/234,891 (predictive maintenance model)

================================================================================
SLIDE 4: TRACTION
--------------------------------------------------------------------------------
• $2.1M ARR (grew from $400K — 12 months ago) — 425% YoY
• 47 enterprise customers (3 Fortune 500 logos: undisclosed)
• 12,400 vehicles on platform
• NPS: 67 (industry avg: 31)
• Gross margin: 71%
• Churn: 2.1% annual (best-in-class for fleet SaaS)

Pilot results:
  - Schneider National pilot: 18% fuel cost reduction, $2.1M annualized savings
  - RoadEx Logistics: 31% reduction in unplanned maintenance downtime

================================================================================
SLIDE 5: MARKET SIZE
--------------------------------------------------------------------------------
TAM: $94B — Global fleet management software + telematics market (2024)
SAM: $22B — North American commercial fleet software (>10 vehicles)
SOM: $1.1B — Addressable with current product in trucking + last-mile (3yr)

Market tailwinds:
• EV fleet transition requires new software-defined management
• FMCSA regulation driving mandatory telematics adoption
• Insurance companies offering premium discounts for AI-monitored fleets
• Autonomous vehicle transition: FleetSync positioned as the software layer

Key competitors:
• Samsara (NYSE: IOT) — $1.1B ARR, hardware-first, data lake not actioned
• Verizon Connect — Legacy, poor UX, no AI layer
• Platform Science — Trucking-only, no maintenance module
• Motive — Strong ELD, weak analytics

FleetSync differentiation: Only platform that closes the loop from sensor → action

================================================================================
SLIDE 6: BUSINESS MODEL
--------------------------------------------------------------------------------
SaaS + Usage pricing:
  • Base platform: $120/vehicle/month (annual contract)
  • Dispatch AI addon: $45/vehicle/month  
  • Predict addon: $35/vehicle/month
  • Comply module: $25/vehicle/month

Average contract value: $195/vehicle/month
Customer segments:
  - SMB (10-100 vehicles): $18K ACV — 60% of customer count
  - Mid-market (100-1000 vehicles): $85K ACV — 30%
  - Enterprise (1000+ vehicles): $420K ACV — 10%

Unit Economics:
  • CAC: $8,200 (blended)
  • LTV: $67,000 (5yr, 2.1% churn)
  • LTV:CAC: 8.2x
  • Payback period: 14 months
  • Gross margin: 71%

================================================================================
SLIDE 7: FINANCIALS
--------------------------------------------------------------------------------
Current: $2.1M ARR | $175K MRR
Burn rate: $620K/month
Runway: 11 months at current burn

Historical growth:
  Q1 2023: $320K ARR
  Q3 2023: $740K ARR  
  Q1 2024: $1.4M ARR
  Q3 2024: $2.1M ARR

Projections (post-raise):
  2025: $8.5M ARR
  2026: $24M ARR
  2027: $58M ARR (assumes enterprise motion fully deployed)

Path to profitability: Q3 2026 at ~$30M ARR

================================================================================
SLIDE 8: THE ASK
--------------------------------------------------------------------------------
Raising: $12M Series A
Lead investor sought | SAFE converts at $85M pre-money cap

Use of funds:
  • Engineering (40%): 8 additional ML engineers, platform expansion
  • Sales & Marketing (35%): Enterprise sales team, 2 regional directors
  • Operations (15%): Customer success, implementation team
  • G&A (10%): Legal, compliance, infrastructure

Post-money runway: 24 months to Series B

================================================================================
SLIDE 9: TEAM
--------------------------------------------------------------------------------
Priya Sharma — CEO & Co-founder
  • PhD Computer Science, Stanford (robotics & ML)
  • 6 years Uber ATG (led perception team, 40-person org)
  • 1 exit: acquired by Bosch for autonomous parking tech ($28M)

Marcus Webb — CTO & Co-founder  
  • 8 years Tesla (Autopilot firmware lead, Model 3 launch team)
  • BS Electrical Engineering, MIT
  • 12 patents in vehicle sensor fusion

Sarah Kim — VP Sales
  • Ex-Samsara (first 10 enterprise sales reps, $0→$40M ARR)
  • 15 years fleet SaaS sales

Engineering: 14 engineers, 9 with ML/systems backgrounds
Advisors: John Martinez (ex-Ryder CTO), Lisa Chen (ex-Partner, Sequoia)

================================================================================
SLIDE 10: WHY NOW
--------------------------------------------------------------------------------
Three converging forces make 2024-2025 the inflection point:

1. REGULATION: FMCSA Phase 2 ELD mandate (2025) forces all carriers onto
   digital platforms — 180,000 fleets still on paper logs

2. EV TRANSITION: 35% of Fortune 500 fleets committed to EV by 2030.
   EV fleet management is fundamentally different — FleetSync built for it.

3. AI MATURITY: LLMs now capable of natural language dispatch commands and
   maintenance report generation — 18 months ago this wasn't production-ready.

We have the data, the team, the product, and the timing.
================================================================================
END OF PITCH DECK
================================================================================
"""
    
    output_path = os.path.join(os.path.dirname(__file__), "fleetsync_ai_sample.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print(f"Sample pitch deck text saved to: {output_path}")
    print("\nNote: To test with the PDF tool, convert this to a PDF using:")
    print("  python -c \"import fitz; ...\" or use any PDF printer.")
    print("\nFor quick testing without PDF, you can modify PDFIngestionTool")
    print("to also accept .txt files, or use a PDF generator like reportlab.")
    
    # Try to create an actual PDF if reportlab is available
    try:
        from reportlab.lib.pagesizes import letter
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        from reportlab.lib.styles import getSampleStyleSheet
        
        pdf_path = os.path.join(os.path.dirname(__file__), "fleetsync_ai_sample.pdf")
        doc = SimpleDocTemplate(pdf_path, pagesize=letter)
        styles = getSampleStyleSheet()
        story = []
        
        for line in content.split('\n'):
            if line.startswith('==='):
                story.append(Spacer(1, 12))
            elif line.startswith('SLIDE'):
                story.append(Paragraph(f"<b>{line}</b>", styles['Heading2']))
            elif line.strip():
                story.append(Paragraph(line, styles['Normal']))
            else:
                story.append(Spacer(1, 6))
        
        doc.build(story)
        print(f"\nPDF also generated at: {pdf_path}")
        print(f"Test with: python main.py --pdf {pdf_path} --startup 'FleetSync AI'")
        
    except ImportError:
        print("\nTip: Install reportlab to auto-generate a test PDF:")
        print("  pip install reportlab")


if __name__ == "__main__":
    generate_sample_deck()
