# Architecture

## Overview

The system follows a linear pipeline: load data, analyze it, generate charts, and assemble everything into a PDF report. Each step is handled by a dedicated module in `src/`.

## Components

- **main.py** — Entry point and orchestrator. Calls each module in sequence and prints progress to the console.
- **src/data_loader.py** — Reads the CSV file using pandas and validates that required columns exist, data types are correct, and rows are complete.
- **src/data_analyzer.py** — Calculates basic metrics (viewers, duration, date range) and extended metrics (subscribers, chat, engagement) from the validated DataFrame.
- **src/chart_generator.py** — Generates 4 PNG charts using matplotlib: audience trend, peak vs average, engagement rate, and stream duration.
- **src/report_builder.py** — Assembles the final PDF using fpdf2: header, metrics table, and chart images.

## Data Flow

```
    [CSV File]
        |
        v
  +--------------+
  | data_loader  |  Read CSV -> Validate columns -> Clean data
  +------+-------+
         |
         v
  +---------------+
  | data_analyzer |  Calculate averages, peaks, totals, engagement
  +------+--------+
         |
    +----+----+
    v         v
 metrics    DataFrame
  dict      (clean)
    |         |
    |         v
    |  +-----------------+
    |  | chart_generator |  Generate 4 PNGs with matplotlib
    |  +--------+--------+
    |           |
    v           v
  +----------------------+
  |   report_builder     |  Assemble PDF: header + table + charts
  +-----------+----------+
              |
              v
        [PDF Report]
```

## Decisions

| Decision | Reason |
|---|---|
| CSV as data source (not API) | Simpler to start; can add API integration later |
| fpdf2 over reportlab | Simpler API, lighter package, sufficient for tables + images |
| matplotlib for charts | Industry standard, extensive documentation, good pandas integration |
| Separate modules per step | Clear separation of concerns; each file does one thing |
| PNG charts inserted into PDF | Decouples chart generation from PDF assembly; charts can be reused independently |
