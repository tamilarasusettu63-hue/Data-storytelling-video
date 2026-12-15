# Data Storytelling Portfolio Project

**A decision-led narrative built from channel performance data.**  
**The story connects revenue growth, a Paid Search conversion decline, and a practical next-quarter action plan.**

## Project overview
This project demonstrates how to turn charts into a narrative for a business audience. It follows the sequence **context → conflict → resolution** and ends with a specific call to action.

## Audience and decision
- **Audience:** E-commerce growth lead and marketing manager
- **Decision:** Where should the team focus next-quarter acquisition effort?

## Key finding
Revenue accelerates toward Q4, but Paid Search conversion weakens in H2. The recommendation is to diagnose Paid Search before increasing its budget, while protecting efficient Organic performance.

## Project structure
```text
data_storytelling_portfolio/
├── README.md
├── story.md
├── data/
│   └── monthly_channel_performance.csv
├── charts/
│   ├── 01_revenue_trend.png
│   ├── 02_conversion_by_channel.png
│   └── 03_channel_efficiency.png
└── src/
    └── analysis.py
```

## How to reproduce
Requires Python 3, pandas, matplotlib, and numpy.

```bash
pip install pandas matplotlib numpy
python src/analysis.py
```

## Portfolio note
The dataset is **synthetic and illustrative**. Do not present its values as real company results. Replace it with a properly permissioned dataset before using this analysis as evidence of business impact.

## Main README link
Add this project to your main GitHub README:

```markdown
### Data Storytelling — Channel Performance
A decision-led data story using context → conflict → resolution, annotated charts, and a clear business recommendation.
[View project](./data_storytelling_portfolio/)
```

## Skills demonstrated
- Audience-first framing and decision definition
- Narrative structure: context, conflict, resolution
- Chart selection and annotation
- Comparative analysis across channels
- Actionable recommendations and caveats
