# Water Recycling Performance Analytics
**Independent learning project — synthetic data, browser prototype, Power BI build pending.** Not Anglian Water work, not real environmental performance. The four sites are fictional. The project is a practice exercise for operational reporting roles, not an assessment of environmental compliance.

## Business questions
- How do recorded spill events and hours change across reporting years?
- Which sites require data completeness or monitoring coverage investigation?
- How can site metadata and annual monitoring data be brought together without double counting?

## Files
- `data/sites.csv`: four sites, one row per fictional site.
- `data/annual_monitoring.csv`: one row per site/year (12 records). 2025 S04 deliberately has missing spill figures; do not treat missing as zero.
- `index.html`: a browser-based interactive prototype that joins the CSVs (not a Power BI report).
- `measures.dax`: candidate DAX measures to test in Power BI Desktop.
- `analysis.sql`: portable SQL query examples; adapt import process and test in chosen database.

## Power BI build steps
1. Import the two CSVs via Get Data > Text/CSV. In Power Query, set SiteID, SiteName and Region to Text; Year and SpillCount to Whole Number; SpillHours and MonitoringCoveragePct to Decimal Number. Keep blank spill figures null.
2. Inspect quality: verify Sites.SiteID unique, annual SiteID + Year unique, no orphan keys; check non-negative counts/hours, coverage 0-100 and missing facts. Preserve original CSVs.
3. In Power BI model view create a one-to-many single-direction relationship from Sites[SiteID] to AnnualMonitoring[SiteID]. Create a year dimension if extending the report; keep the sample model grain explicit.
4. Rename the imported tables Sites and AnnualMonitoring; add and test the DAX measures in measures.dax.
5. Create a report page with slicer on Year, cards for matched spill totals/hours, average spill duration and incomplete returns; bar charts by site and a quality table. Add a second page for trends across years and a note about fictional data.
6. Validate 2025 expected paired totals: 87 spills, 200 hours, 3 complete records of 4; 1 below 90% coverage. Average duration = 200 / 87 = 2.29885 hours. Coverage threshold is an illustrative review flag, not a compliance judgement.
7. Review the report manually, save a .pbix and export screenshots. Add them to this folder only when actually created and validated.

### Public data extension
For a later real-data version, use the Environment Agency's [Event Duration Monitoring annual returns](https://www.data.gov.uk/dataset/19f6064d-7356-466f-844e-d20ea10ae9fd/storm-overflow-annual-returns). Inspect actual reporting definitions, site identifiers, missing returns and licence before downloading or redistributing. Label real results and source periods separately from this synthetic exercise.

### Interpretation
These are synthetic recorded spill metrics, not treatment volumes, permit breach counts or absolute environmental impact. Incomplete records are excluded from paired totals rather than assumed to be zero. Data coverage is a quality indicator. Differences in site characteristics and weather can affect real performance, and would need investigation before drawing conclusions.
