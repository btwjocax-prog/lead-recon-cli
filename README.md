\# 🕵️ LeadRecon CLI — B2B Lead Extractor \& Technical Website Auditor



Fast command-line tool (CLI) written in Python to extract publicly available corporate contacts (emails and phone numbers) and audit basic technical flaws on company websites (missing SSL/HTTPS, CMS detection, missing contact info).



> \*\*🚀 Need to extract hundreds of leads by city and niche with zero limits?\*\*

> Get \*\*\[LeadRecon PRO (Unlimited + Automated City/Niche Search + Windows .exe)]([https://jocax.gumroad.com/l/leadrecon-pro](https://jocax.gumroad.com/l/leadrecon-pro))\*\* — one-time payment, no monthly fees.



\---



\## ⚡ Features (Open-Source Version)

\- \*\*Multithreaded Scraping:\*\* Scans dozens of websites in seconds using `ThreadPoolExecutor`.

\- \*\*Deep Contact Extraction:\*\* Scrapes corporate emails and phone numbers from both the homepage and automatically detected "Contact / About" pages.

\- \*\*Automated Technical Audit:\*\* Checks for valid SSL/HTTPS certificates and detects technologies (such as WordPress) to generate actionable B2B sales hooks.

\- \*\*Clean CSV Export:\*\* Exports structured data ready for Excel or any CRM.



\---



\## 🛠️ Installation \& Usage



1\. \*\*Clone the repository and install dependencies:\*\*

&#x20;  ```bash

&#x20;  git clone https://github.com

&#x20;  cd lead-recon-cli

&#x20;  pip install -r requirements.txt

&#x20;  ```



2\. \*\*Create a `sites.txt` file with one domain per line:\*\*

&#x20;  ```text

&#x20;  example1.com

&#x20;  example2.pt

&#x20;  ```



3\. \*\*Run the extractor:\*\*

&#x20;  ```bash

&#x20;  python lead\_recon.py -i sites.txt -o leads.csv

&#x20;  ```



\---



\## ⚠️ Legal Disclaimer

This tool is designed strictly for educational purposes and scraping publicly available corporate data (B2B) in compliance with GDPR. Always respect website terms of service and local data privacy laws.



\## 📄 License

Distributed under the MIT License.



