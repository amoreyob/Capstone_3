# EmporiUm South Sales Analysis

**Capstone 3 · Eyob Legesse · Year Up United Data Analytics Training Academy**

This report covers January 2022 through December 2025 for Florida, South Carolina, and Texas. It combines store sales in the assigned states with online sales delivered to those states. It is designed for regional director Andy Gisselquist, territory managers, and store managers.

| Page | What it shows |
| --- | --- |
| Sales Performance | Monthly sales for all 48 months, sales by product category, and total, in-store, and online revenue. State and channel slicers are available. |
| Markets & Bestsellers | The share of revenue for each state and the top 10 general-audience titles with author and sales dollars. Filter by year or channel, or select a state in the donut chart to filter the rankings. |

## Findings

- South revenue totaled **$15,817,592.08**. In-store contributed **$7,996,850.12** and online contributed **$7,820,741.96**.
- Revenue rose from **$3,250,018.41 in 2024** to **$6,913,067.63 in 2025**, up **112.7%**. The strongest month was **May 2025 at $815,595.94**.
- **Technology & Accessories** generated **$11,503,243.89**, or **72.7%** of all South revenue.
- **Texas** led with **$8,330,564.57 (52.7%)**, followed by Florida at **$6,092,424.60 (38.5%)** and South Carolina at **$1,394,602.91 (8.8%)**.
- *Harry Potter and the Sorcerer’s Stone* by **J.K. Rowling** led the general-audience ranking with **$10,845.00**, followed by *Dune* by Frank Herbert at **$8,625.92**.

Investigate the 2025 increase by technology product and sales channel, starting with May. Consider a small online bestseller promotion in Texas and an in-store display test in Florida. Measure the outcome against ordinary sales, margin, and availability.

## Open and submit the report

1. Extract the full project to a short folder path. Open **Legesse_capstone3.pbip** in current **Power BI Desktop for Windows**. Keep the report and semantic model folders beside the project file.
2. Select **Home → Refresh** to load the embedded course-data snapshot. Accept **Apply changes** if prompted. Check the two report tabs and the totals above. No source file paths are needed for this snapshot.
3. Select **File → Save as** and choose **Power BI Desktop file (.pbix)**. Save it as **Legesse_capstone3.pbix** in **Capstone_3**. Publish that file to the class Power BI workspace and verify the report opens there.
4. Add the final Power BI file, README, and project materials to your GitHub repository named **Capstone_3**. Use the account and repository visibility specified by your class. Keep meaningful commits as you work.
5. Record your approximately 10-minute presentation in Power BI, then put its accessible link in the next section. Use the live pitch notes for the 5-minute class presentation.

For a quick view before opening Power BI, open [Emporium_South_Report.html](Emporium_South_Report.html) in a web browser. It works offline.

## Video

**Captioned rehearsal** — [Capstone_3_Demo_Rehearsal.mp4](Rehearsal/Capstone_3_Demo_Rehearsal.mp4) is a 10-minute walkthrough of the interactive preview with on-screen captions.

**Final class recording** — Add the link to your own Power BI recording after uploading it.

**Rehearsal materials** — [Demo_Script.md](Demo_Script.md) has the timed walkthrough and filter cues. [Live_Pitch.md](Live_Pitch.md) is the five-minute screen-share pitch. [Peer_Review_Template.md](Peer_Review_Template.md) has the five required Teams headings and two prompts for each. Personalize it with evidence from each classmate’s work.

## Data and model

The two course inputs were **Capstone3_Sample_Sales.xlsx** and **book list.txt**. Store IDs were joined to **Store Locations**. Online rows used **Ship-to State** and dates built from year, month, and day. Both channels joined the product catalog by product number. The product master corrected 13,824 inconsistent store category entries, including 9,132 art-supply rows marked N/A and 4,692 book rows labeled General.

The model totals **70,870 source sales rows** from both channels. Its model grain is **month × state × channel × product**. Months, Markets, and Products each have a one-to-many relationship to Sales. Book ranks are by sales dollars within the selected filters, and authors come from the 90 matched titles in the stock list. Textbooks and catalog titles outside that list are excluded from the ranking. The general-books category bar includes the full catalog category.

[Data_Audit.csv](Data_Audit.csv) holds control totals. [Prepare_Data.py](Prepare_Data.py) reproduces the snapshot inputs from the two original files using Python and openpyxl. [Rebuild_From_Workbook.pq](Rebuild_From_Workbook.pq) is the Power Query equivalent. To use it, set the source folder and paste the code into a connection-only blank query named **Raw Source**. Reference its Sales and Products fields from the corresponding model queries. Keep the existing column names and relationships.

Microsoft's [Power BI project documentation](https://learn.microsoft.com/power-bi/developer/projects/projects-overview) covers opening Power BI projects and saving them as PBIX files.
