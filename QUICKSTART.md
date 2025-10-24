# Quick Start Guide - EEG File Analyzer

## 🚀 Getting Started in 5 Minutes

### Step 1: Install Dependencies

```bash
pip install mne numpy pandas scipy matplotlib seaborn
```

### Step 2: Prepare Your EEG File

Make sure you have an EEG file in one of the supported formats:
- `.edf` (European Data Format)
- `.fif` (Neuromag FIF)
- `.set` (EEGLAB)
- `.vhdr` (BrainVision)
- `.bdf` (Biosemi Data Format)

### Step 3: Run the Analyzer

```bash
python analyze_eeg.py path/to/your/eeg_file.edf
```

That's it! The analyzer will:
1. Load your EEG file
2. Perform comprehensive analysis
3. Generate reports in the `./eeg_reports` directory

### Step 4: View the Results

Open the HTML report in your browser:
```bash
# Windows
start eeg_reports\eeg_analysis_report.html

# Linux/Mac
open eeg_reports/eeg_analysis_report.html
```

## 📋 Command Line Options

### Basic usage:
```bash
python analyze_eeg.py <eeg_file>
```

### Specify output directory:
```bash
python analyze_eeg.py <eeg_file> --output_dir custom_reports
```

### Skip plots (faster):
```bash
python analyze_eeg.py <eeg_file> --no-plots
```

## 🐍 Python API Quick Example

```python
from eeg_analyzer import EEGAnalyzer, ReportGenerator

# Load and analyze
analyzer = EEGAnalyzer('your_file.edf')
results = analyzer.run_full_analysis()

# Generate reports
report_gen = ReportGenerator(results)
report_gen.generate_full_report()
```

## 📊 What You Get

After running the analyzer, you'll find these files in the output directory:

```
eeg_reports/
├── eeg_analysis_report.txt          # Detailed text report
├── eeg_analysis_report.html         # Interactive HTML report
├── channel_statistics.png           # Channel stats visualization
├── frequency_bands.png              # Frequency band analysis
└── relative_power_heatmap.png       # Power distribution heatmap
```

## 🔍 What's Analyzed

### Basic Information
- Number of channels
- Sampling rate
- Recording duration
- Channel names and types

### Channel Statistics
- Mean, standard deviation, variance
- Min, max, median, range
- Skewness and kurtosis
- RMS and zero crossings

### Frequency Analysis
Power in 5 frequency bands:
- **Delta** (0.5-4 Hz): Deep sleep
- **Theta** (4-8 Hz): Drowsiness
- **Alpha** (8-13 Hz): Relaxed wakefulness
- **Beta** (13-30 Hz): Active thinking
- **Gamma** (30-50 Hz): High-level cognition

### Artifact Detection
- High amplitude channels
- Flat/dead channels
- High-frequency noise

### Signal Quality
- Signal-to-Noise Ratio (SNR)
- Data completeness
- Channel quality metrics

## 💡 Quick Tips

### Analyzing Multiple Files
Create a simple batch script:

```python
import os
from eeg_analyzer import EEGAnalyzer, ReportGenerator

for file in os.listdir('my_eeg_data'):
    if file.endswith('.edf'):
        analyzer = EEGAnalyzer(f'my_eeg_data/{file}')
        results = analyzer.run_full_analysis()
        
        report_gen = ReportGenerator(
            results, 
            output_dir=f'reports/{file[:-4]}'
        )
        report_gen.generate_full_report()
```

### Memory Management for Large Files
For very large files, you can disable preloading:

```python
analyzer = EEGAnalyzer('large_file.edf', preload=False)
```

### Accessing Individual Analysis Steps

```python
analyzer = EEGAnalyzer('file.edf')

# Get only what you need
basic_info = analyzer.get_basic_info()
stats = analyzer.analyze_channel_statistics()
freq_bands = analyzer.analyze_frequency_bands()
artifacts = analyzer.detect_artifacts()
quality = analyzer.analyze_signal_quality()
```

## 🎯 Common Use Cases

### 1. Quick Quality Check
```bash
python analyze_eeg.py recording.edf --no-plots
```
Review the text report to quickly assess data quality.

### 2. Detailed Analysis
```bash
python analyze_eeg.py recording.edf
```
Get full analysis with visualizations.

### 3. Batch Processing
Use the example script:
```bash
python examples/eeg_analysis_example.py
```
Uncomment `example_4_batch_processing()` and run.

### 4. Custom Analysis
Modify the analyzer for your specific needs - see `examples/eeg_analysis_example.py` for inspiration.

## ❓ Troubleshooting

### "File not found" error
- Double-check the file path
- Use absolute paths if relative paths don't work

### "Failed to load EEG file" error  
- Verify the file format is supported
- Check if the file is corrupted
- Try opening it in MNE-Python directly first

### Memory errors
- Use `preload=False` for large files
- Process files in batches
- Close other applications to free up RAM

### Missing dependencies
```bash
pip install mne numpy pandas scipy matplotlib seaborn
```

## 📚 Next Steps

- Read the full documentation in `README_EEG_ANALYZER.md`
- Check out examples in `examples/eeg_analysis_example.py`
- Explore the Braindecode documentation for more EEG analysis tools

## 🤝 Need Help?

- Check the full README: `README_EEG_ANALYZER.md`
- Review examples: `examples/eeg_analysis_example.py`
- Consult MNE-Python docs: https://mne.tools/

---

Happy analyzing! 🧠✨
