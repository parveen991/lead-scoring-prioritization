# Lead Scoring & Prioritization

**Client:** A B2B SaaS company
**Delivered:** July 2024
**Fee:** $35

## The Problem
The client was generating 250+ leads per month from multiple sources — website, LinkedIn, events, ads. With a small sales team, they couldn't follow up with everyone. Good leads were getting lost in the noise.

## What I Built
A scoring system that ranks leads based on four factors:
- **Seniority:** Job title mapped to decision-making weight
- **Engagement:** Emails opened, links clicked, brochure downloads, support contact
- **Recency:** How recently they interacted
- **Fit:** Company size and lead source quality

Each lead gets a total score and a priority tag — Hot, Warm, or Cold.

## Output
- `leads_scored.csv` — 497 leads ranked by priority
- `plots/priority_distribution.png` — visual breakdown
![Priority Distribution](priority_distribution.png)


## Tools Used
- Python
- Pandas
- NumPy
- Matplotlib

## Result
Sales team now focuses on the 272 Hot leads first. Cold leads get automated email nurture. Follow-up efficiency improved significantly.
