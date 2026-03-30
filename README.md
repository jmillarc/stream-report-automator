# Stream Performance Report Automator

> Python script that reads YouTube streaming metrics from a CSV file and generates a professional PDF report with summary tables and visual charts.

Built to automate the kind of post-show performance reports that a content producer would typically create manually in spreadsheets.

## Stack

- Python 3
- pandas — data loading and manipulation
- matplotlib — chart generation (line, bar, grouped bar)
- fpdf2 — PDF report generation

## Installation

```bash
# Clone the repository
git clone https://github.com/jmillarc/stream-report-automator
cd stream-report-automator

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

This will:
1. Load streaming data from `data/sample_stream_data.csv`
2. Calculate key metrics (average viewers, peak viewers, engagement rate, etc.)
3. Generate 4 charts (audience trend, peak vs avg, engagement, duration)
4. Produce a PDF report in the `output/` folder

### Using your own data

Replace `data/sample_stream_data.csv` with your own CSV file. Required columns:

| Column | Type | Required |
|---|---|---|
| `date` | YYYY-MM-DD | Yes |
| `stream_title` | string | Yes |
| `duration_minutes` | int | Yes |
| `avg_viewers` | int | Yes |
| `peak_viewers` | int | Yes |
| `new_subscribers` | int | No |
| `chat_messages` | int | No |
| `clips_created` | int | No |
| `engagement_rate` | float | No |

Update the `CHANNEL_CONFIG` dictionary in `main.py` with your channel name and CSV path.

## Sample Output

The generated PDF includes:

- **Page 1:** Header with channel name, date range, and a metrics summary table
- **Page 2:** Audience trend line chart (average viewers over time)
- **Page 3:** Retention analysis (peak vs average viewers per episode)
- **Page 4:** Community engagement rate per episode
- **Page 5:** Stream duration comparison

## Architecture

```
CSV File → data_loader → data_analyzer → chart_generator → report_builder → PDF
```

See [docs/architecture.md](docs/architecture.md) for the full system diagram.

## Project Structure

```
├── main.py                  # Entry point — orchestrates the full pipeline
├── src/
│   ├── data_loader.py       # CSV reading and validation
│   ├── data_analyzer.py     # Metrics calculation
│   ├── chart_generator.py   # Chart generation with matplotlib
│   ├── report_builder.py    # PDF assembly with fpdf2
│   └── transcriber.py       # Audio/video to text transcription (Whisper)
├── data/
│   └── sample_stream_data.csv
├── transcriptions/          # Generated .txt files (not tracked in git)
├── output/                  # Generated reports (not tracked in git)
└── requirements.txt
```

---

## Module 2 — Audio/Video Transcriber

> Transcribes `.wav`, `.mp3`, and `.mp4` files to `.txt` using OpenAI Whisper running locally (no API key required).

Built for content creators who need to convert recorded interviews, podcasts, or live stream recordings into text for post-production workflows.

### Additional requirement

```bash
brew install ffmpeg
```

### Usage

```bash
python src/transcriber.py
```

Enter the path to your audio or video file when prompted. The transcription will be saved in the `transcriptions/` folder.

### How it works

```
Audio/Video file → Whisper (small model, local) → .txt file in transcriptions/
```

- Detects and transcribes Spanish by default
- Supports `.wav`, `.mp3`, `.mp4`
- First run downloads the Whisper model (~480MB, one time only)

---

## Author

Jonathan Millar — [github.com/jmillarc](https://github.com/jmillarc)
