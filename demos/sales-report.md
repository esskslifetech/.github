# Which product earned the most?

**[Download the Excel workbook](https://github.com/esskslifetech/.github/raw/refs/heads/main/demos/Weekly-sales.xlsx)**. In **Inputs**, change Planner units in B4 from 45 to 50. Open **Report** to see weekly revenue rise from $2,280 to $2,380 and print that sheet. The workbook uses fictional data and needs no macros or Python.

### Try it in a browser

Right-click **[the offline sales calculator](https://github.com/esskslifetech/.github/raw/refs/heads/main/demos/Stationery.html)** and choose **Save link as**. Name the file `Stationery.html` and open it in Chrome. Change Planner units from 45 to 50 and watch the total rise from $2,280 to $2,380. Choose **Print or save PDF** to keep a copy. The calculator runs locally without Python. [Inspect the HTML](Stationery.html)

A stationery shop sold 200 pencils and just 45 planners. The planners brought in **$900**. That's $500 more than the pencils. This free example turns a fictional Excel sheet into a one-page PDF with revenue bars for each product.

| Product | Units | Unit price | Revenue |
| --- | ---: | ---: | ---: |
| Notebook | 80 | $9 | $720 |
| Pencil | 200 | $2 | $400 |
| Planner | 45 | $20 | $900 |
| Marker | 65 | $4 | $260 |
| **Total** | **390** | | **$2,280** |

![One-page PDF showing fictional sales of $2,280, with planners leading at $900](report-preview.png)

## Make the report locally

Save [sales_demo.py](sales_demo.py) using GitHub's Download raw file button. In a fresh folder with Python 3.12, run these commands.

```sh
python -m pip install openpyxl reportlab
python sales_demo.py
```

Open `stationery-demo/sales.pdf`. The script also creates `stationery-demo/sample.xlsx`. It runs locally and makes no network requests.

**Try a change.** Rename the PDF, then change Planner units from 45 to 50 in cell B4 of the sample workbook. Save and close it. Run `python sales_demo.py` again. The new total should be **$2,380**. The script leaves the workbook alone and refuses to overwrite an existing PDF.

Use trusted sample files only. Keep the three original headers and 1–8 rows. Use short printable ASCII product names (up to 18 characters), whole units from 0 to 99,999 and USD prices from 0 to 9,999 with up to two decimal places. Use literal numbers instead of formulas.

## Need your own weekly report?

[Message ESS KS Life Tech on Fiverr](https://www.fiverr.com/ks123_/automate-repetitive-file-and-spreadsheet-tasks-with-python) with an example like this one.

> Every Friday I export an XLSX with Product, Units and Price. I need one PDF showing revenue by product and a total. My file has about 200 rows. Can you confirm the scope before I order?

Use fictional rows and include any special rules, such as how to handle returns. Keep messages and payment on the guardian-managed Fiverr account.
