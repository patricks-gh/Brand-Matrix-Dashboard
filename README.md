<div align="center">
  <h1>BRAND MATRIX: End-to-End Data Analytics Platform</h1>
  <br>
  <p>
    <img src="https://img.shields.io/badge/Google%20Sheets-34A853?style=for-the-badge&logo=google-sheets&logoColor=white" align="center"/>
    <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" align="center"/>
    <img src="https://img.shields.io/badge/dbt-FF694B?style=for-the-badge&logo=dbt&logoColor=white" align="center"/>
    <img src="https://img.shields.io/badge/DuckDB-FFF000?style=for-the-badge&logo=duckdb&logoColor=black" align="center"/>
    <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white" align="center"/>
  </p>
</div>

<hr>

## Table of Contents
1. [Project Overview](#1-project-overview)
2. [Business Impact](#2-business-impact)
3. [Data Architecture](#3-data-architecture)
4. [Advanced Analytics Features](#4-advanced-analytics-features)
5. [Local Setup & Deployment](#5-local-setup--deployment)

<hr>

## 1. Project Overview

<blockquote>
  <b>Transforming raw data into a strategic business asset.</b>
</blockquote>

What started as a simple list of skincare products has been re-architected into a fully automated analytics mechanism. Instead of manually sifting through rows of spreadsheet data, key persons now have a live, interactive dashboard that answers critical business questions instantly.


<div align="center">
  <img src="assets/page_1.png" alt="Brand Matrix Dashboard - View 1" width="100%" />
  <br><br>
  <img src="assets/page_2.png" alt="Brand Matrix Dashboard - View 2" width="100%" />
</div>

<hr>

## 2. Business Impact

<table width="100%">
  <tr>
    <th width="50%" align="left">The Challenge</th>
    <th width="50%" align="left">The Solution</th>
  </tr>
  <tr>
    <td valign="top"><b>Static Data:</b> A massive, hard-to-read spreadsheet of skincare products.</td>
    <td valign="top"><b>Automated Pipeline:</b> Data is extracted, cleaned, and refreshed automatically.</td>
  </tr>
  <tr>
    <td valign="top"><b>Market Blind Spots:</b> Hard to visualize which brands dominate the shelf.</td>
    <td valign="top"><b>Vendor Analytics:</b> Instant visibility into brand fragmentation and catalog size.</td>
  </tr>
  <tr>
    <td valign="top"><b>Manual Reporting:</b> Hours spent manually creating and validating fragile formula-based reports.</td>
    <td valign="top"><b>Executive Dashboard:</b> A premium, real-time UI built for quick decision-making.</td>
  </tr>
</table>

<hr>

## 3. Data Architecture

<blockquote>
  Our pipeline follows a robust ELT (Extract, Load, Transform) framework <b>utilizing the Medallion Architecture</b>. By front-loading the heavy analytical computation into the data warehouse phase, we ensure the dashboard queries highly optimized, pre-aggregated data. This means the frontend never takes a performance hit when loading datasets.
</blockquote>

<br>

<table width="100%">
  <tr>
    <td valign="top" width="33%">
      <div align="center">
        <h3>1. Data Ingestion</h3>
        <i>Bronze Layer: Google Sheets</i>
      </div>
      <hr>
      <ul>
        <li><b>The Source:</b> The raw backend data lives in Google Sheets, acting as a live, accessible database for catalog entry.</li>
        <li><b>The Extraction:</b> Python scripts seamlessly extract and load data into our analytical database, ensuring the dashboard always reflects the latest data.</li>
      </ul>
    </td>
    <td valign="top" width="33%">
      <div align="center">
        <h3>2. OLAP & Modeling</h3>
        <i>Silver/Gold Layers: DuckDB + dbt</i>
      </div>
      <hr>
      <ul>
        <li><b>DuckDB:</b> Serves as our lightning-fast, in-process analytical database, capable of querying massive datasets with zero latency.</li>
        <li><b>dbt:</b> The brain of the operation. We use dbt to write modular SQL models, run data tests, and handle advanced analytics. Raw data is cleaned, normalized, and aggregated into staging (<code>stg_</code>) and aggregate (<code>agg_</code>) tables.</li>
      </ul>
    </td>
    <td valign="top" width="33%">
      <div align="center">
        <h3>3. Presentation</h3>
        <i>The Dashboard: Streamlit + Plotly</i>
      </div>
      <hr>
      <ul>
        <li><b>The Application:</b> A high-performance Streamlit dashboard querying DuckDB directly.</li>
        <li><b>Custom UI/UX:</b> We bypassed standard widget limitations using custom CSS grids, bespoke HTML tables, and dynamic Plotly donut charts to create a premium editorial design.</li>
      </ul>
    </td>
  </tr>
</table>

<hr>

## 4. Advanced Analytics Features

<table width="100%">
  <tr>
    <td valign="top" width="33%">
      <div align="center"><b>Vendor Fragmentation Analysis</b></div>
      <hr>
      Automated tiering logic that categorizes brands into Large (40+ items), Medium (20-39 items), and Small (&lt;20 items) vendors.
    </td>
    <td valign="top" width="33%">
      <div align="center"><b>Inventory Concentration</b></div>
      <hr>
      Mathematical models measuring how much shelf space the top-performing brands command vs. the long tail.
    </td>
    <td valign="top" width="33%">
      <div align="center"><b>Ghost-Data Eradication</b></div>
      <hr>
      Multi-layered data cleaning (Regex + Pandas) to ensure zero nulls, hidden characters, or orphaned rows make it to the presentation layer.
    </td>
  </tr>
</table>

<hr>

## 5. Local Setup & Deployment


<h3><kbd>Step 1</kbd> Clone the Repository</h3>

```bash
git clone [https://github.com/your-username/beauty-hub-brand-matrix.git](https://github.com/your-username/beauty-hub-brand-matrix.git)
cd beauty-hub-brand-matrix
```

<br>

<h3><kbd>Step 2</kbd> Secure Credential Setup</h3>

<blockquote>
  <b>Security Notice: Sibling Directory Architecture</b><br><br>
  For security, this project expects environment variables and Google Sheets credentials to be stored entirely outside the repository.
  <ul>
    <li>Create a new folder named <kbd>Keys</kbd> at the same directory level as the project folder (a sibling directory).</li>
    <li>Copy the provided <kbd>.env.example</kbd> file into the <kbd>Keys</kbd> folder and rename it to <kbd>.env</kbd>.</li>
    <li>Place your Google Service Account JSON file inside the <kbd>Keys</kbd> folder.</li>
    <li>Update the new <kbd>.env</kbd> file to match your local paths and database settings.</li>
    <li>Go to <kbd>config/settings.py</kbd> to adjust the directory levels and other functions if needed.</li>
  </ul>
</blockquote>

<br>

<h3><kbd>Step 3</kbd> Install Dependencies</h3>

```bash
uv sync
```

<br>

<h3><kbd>Step 4</kbd> Run the Data Pipeline</h3>

```bash
python -m main.run_pipeline
```

<br>

<h3><kbd>Step 5</kbd> (Optional) Peek at the DuckDB Data</h3>

<blockquote>
  To verify the data transformations were successful before launching the UI, you can run the built-in preview script:
</blockquote>

```bash
python -m main.data_preview
```

<br>

<h3><kbd>Step 6</kbd> Launch the Application</h3>

```bash
python -m streamlit run main/streamlit_app.py
```