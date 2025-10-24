# Complete Usage Guide - EEG File Analyzer

## ✅ Installation Complete!

Your EEG Analyzer is fully installed and working! All tests have passed successfully.

---

## 🚀 Quick Start (3 Methods)

### Method 1: Run Demo (Recommended First Step)

```bash
python demo_analyzer.py
```

This creates sample EEG data and generates a complete analysis report in `demo_reports/`.

**What you get:**
- Sample EEG file
- Complete analysis report (TXT & HTML)
- Visualization plots

### Method 2: Analyze Your Own EEG File

```bash
python analyze_eeg.py path/to/your/eeg_file.edf
```

**Supported formats:**
- `.edf` - European Data Format
- `.fif` - Neuromag FIF
- `.set` - EEGLAB
- `.vhdr` - BrainVision
- `.bdf` - Biosemi

**Output location:** `./eeg_reports/`

### Method 3: Python Script

```python
from eeg_analyzer import EEGAnalyzer, ReportGenerator

# Load and analyze
analyzer = EEGAnalyzer('your_file.edf')
results = analyzer.run_full_analysis()

# Generate reports
ReportGenerator(results).generate_full_report()
```

---

## 📊 What Gets Analyzed

### 1. Basic Information
- Number of channels
- Channel names
- Sampling rate
- Recording duration
- Filter settings

### 2. Channel Statistics (12 metrics per channel)
- Mean, Standard Deviation, Variance
- Min, Max, Median, Range
- Skewness, Kurtosis
- RMS, Zero Crossings

### 3. Frequency Band Analysis
| Band | Frequency | Brain State |
|------|-----------|-------------|
| Delta | 0.5-4 Hz | Deep sleep |
| Theta | 4-8 Hz | Drowsiness |
| Alpha | 8-13 Hz | Relaxed |
| Beta | 13-30 Hz | Active thinking |
| Gamma | 30-50 Hz | High cognition |

### 4. Artifact Detection
- High amplitude channels
- Flat/dead channels
- High-frequency noise

### 5. Signal Quality Assessment
- Signal-to-Noise Ratio (SNR)
- Data completeness
- Channel quality metrics

---

## 📁 Output Files

After analysis, you'll find these files in the output directory:

```
eeg_reports/
├── eeg_analysis_report.txt          # Detailed text report
├── eeg_analysis_report.html         # Interactive HTML report
├── channel_statistics.png           # Channel metrics plot
├── frequency_bands.png              # Frequency analysis
└── relative_power_heatmap.png       # Power distribution
```

---

## 💻 Command Line Options

### Basic Analysis
```bash
python analyze_eeg.py file.edf
```

### Custom Output Directory
```bash
python analyze_eeg.py file.edf --output_dir my_reports
```

### Skip Visualizations (Faster)
```bash
python analyze_eeg.py file.edf --no-plots
```

### Help
```bash
python analyze_eeg.py --help
```

---

## 🐍 Python API Examples

### Example 1: Quick Analysis
```python
from eeg_analyzer import EEGAnalyzer, ReportGenerator

analyzer = EEGAnalyzer('recording.edf')
results = analyzer.run_full_analysis()
ReportGenerator(results).generate_full_report()
```

### Example 2: Step-by-Step Analysis
```python
analyzer = EEGAnalyzer('recording.edf')

# Individual analyses
basic_info = analyzer.get_basic_info()
print(f"Channels: {basic_info['n_channels']}")

stats = analyzer.analyze_channel_statistics()
print(stats.head())

freq_bands = analyzer.analyze_frequency_bands()
print(freq_bands[['channel', 'Alpha_power']])

artifacts = analyzer.detect_artifacts()
print(f"Bad channels: {len(artifacts['flat_channels'])}")

quality = analyzer.analyze_signal_quality()
print(f"SNR: {quality['overall_snr']:.2f} dB")
```

### Example 3: Custom Report Location
```python
from eeg_analyzer import EEGAnalyzer, ReportGenerator

analyzer = EEGAnalyzer('file.edf')
results = analyzer.run_full_analysis()

report_gen = ReportGenerator(results, output_dir='./my_custom_reports')
report_gen.generate_text_report('my_report.txt')
report_gen.generate_html_report('my_report.html')
```

### Example 4: Batch Processing
```python
import os
from eeg_analyzer import EEGAnalyzer, ReportGenerator

data_dir = './eeg_files'
for filename in os.listdir(data_dir):
    if filename.endswith('.edf'):
        file_path = os.path.join(data_dir, filename)
        
        analyzer = EEGAnalyzer(file_path)
        results = analyzer.run_full_analysis()
        
        output_dir = f'./reports/{filename[:-4]}'
        ReportGenerator(results, output_dir=output_dir).generate_full_report()
```

### Example 5: Access Raw MNE Object
```python
analyzer = EEGAnalyzer('file.edf')

# Access the MNE Raw object
raw = analyzer.raw

# Apply custom preprocessing
raw.filter(l_freq=1.0, h_freq=40.0)

# Get data
data = raw.get_data()

# Your custom analysis here...
```

---

## 🔧 Working with Braindecode

### Load Braindecode Dataset
```python
from braindecode.datasets import MOABBDataset
from eeg_analyzer import EEGAnalyzer, ReportGenerator
import tempfile

# Load dataset
dataset = MOABBDataset(dataset_name="BNCI2014001", subject_ids=[1])
raw = dataset.datasets[0].raw

# Save to temp file
with tempfile.NamedTemporaryFile(suffix='_raw.fif', delete=False) as tmp:
    raw.save(tmp.name, overwrite=True)
    
    # Analyze
    analyzer = EEGAnalyzer(tmp.name)
    results = analyzer.run_full_analysis()
    
    ReportGenerator(results).generate_full_report()
```

---

## 📖 Available Documentation

1. **[QUICKSTART.md](QUICKSTART.md)** - 5-minute quick start guide
2. **[README_EEG_ANALYZER.md](README_EEG_ANALYZER.md)** - Complete documentation
3. **[EEG_ANALYZER_SUMMARY.md](EEG_ANALYZER_SUMMARY.md)** - System overview
4. **[examples/eeg_analysis_example.py](examples/eeg_analysis_example.py)** - Code examples

---

## 🎯 Common Use Cases

### Use Case 1: Quality Check Before Analysis
```bash
python analyze_eeg.py recording.edf --no-plots
# Review eeg_reports/eeg_analysis_report.txt
```

### Use Case 2: Generate Publication Figures
```bash
python analyze_eeg.py recording.edf
# Use plots in eeg_reports/*.png
```

### Use Case 3: Compare Multiple Recordings
```python
# Create batch processing script
files = ['subject1.edf', 'subject2.edf', 'subject3.edf']
for f in files:
    analyzer = EEGAnalyzer(f)
    results = analyzer.run_full_analysis()
    ReportGenerator(results, output_dir=f'reports/{f[:-4]}').generate_full_report()
```

### Use Case 4: Extract Specific Metrics
```python
analyzer = EEGAnalyzer('file.edf')
freq_bands = analyzer.analyze_frequency_bands()

# Save only alpha power to CSV
alpha_data = freq_bands[['channel', 'Alpha_power', 'Alpha_relative']]
alpha_data.to_csv('alpha_power.csv', index=False)
```

---

## ⚡ Performance Tips

### For Large Files (>1GB)
```python
# Use lazy loading
analyzer = EEGAnalyzer('large_file.edf', preload=False)
```

### For Batch Processing
```python
# Process files one at a time to manage memory
for file in large_file_list:
    analyzer = EEGAnalyzer(file)
    results = analyzer.run_full_analysis()
    ReportGenerator(results).generate_full_report()
    del analyzer  # Free memory
```

### Skip Visualizations for Speed
```bash
python analyze_eeg.py file.edf --no-plots
```

---

## 🐛 Troubleshooting

### Problem: "File not found"
**Solution:** Use absolute paths
```python
import os
file_path = os.path.abspath('data/recording.edf')
analyzer = EEGAnalyzer(file_path)
```

### Problem: "Failed to load EEG file"
**Solution:** Check file format and integrity
```python
import mne
# Test if MNE can load it
raw = mne.io.read_raw('file.edf', preload=False)
```

### Problem: Memory Error
**Solution:** Use lazy loading
```python
analyzer = EEGAnalyzer('large_file.edf', preload=False)
```

### Problem: Module Import Error
**Solution:** Reinstall dependencies
```bash
pip install -r eeg_analyzer_requirements.txt
```

---

## 📊 Example Workflow

### Complete Analysis Workflow

```python
# 1. Import modules
from eeg_analyzer import EEGAnalyzer, ReportGenerator
import pandas as pd

# 2. Load and analyze
print("Analyzing EEG file...")
analyzer = EEGAnalyzer('recording.edf')
results = analyzer.run_full_analysis()

# 3. Check quality
quality = results['signal_quality']
if quality['channel_quality_ratio'] < 0.8:
    print("⚠️  Warning: Low signal quality!")
    print(f"Bad channels: {quality['n_channels_bad']}")

# 4. Check artifacts
artifacts = results['artifacts']
if len(artifacts['flat_channels']) > 0:
    print("⚠️  Flat channels detected:")
    for ch in artifacts['flat_channels']:
        print(f"  - {ch['channel']}")

# 5. Generate reports
print("Generating reports...")
report_gen = ReportGenerator(results, output_dir='./analysis_results')
outputs = report_gen.generate_full_report()

# 6. Export specific data
stats_df = results['channel_statistics']
stats_df.to_csv('channel_stats.csv', index=False)

freq_df = results['frequency_bands']
freq_df.to_csv('frequency_bands.csv', index=False)

print("✅ Analysis complete!")
print(f"📁 Reports in: ./analysis_results")
```

---

## 🎓 Learning Path

1. **Start Here**: Run `python demo_analyzer.py`
2. **Read**: `QUICKSTART.md`
3. **Try**: Analyze your own file with `python analyze_eeg.py your_file.edf`
4. **Explore**: Study `examples/eeg_analysis_example.py`
5. **Customize**: Modify analyzer for your specific needs

---

## 📞 Support Resources

- **Documentation**: All .md files in project root
- **Examples**: `examples/eeg_analysis_example.py`
- **Source Code**: `eeg_analyzer/` directory
- **MNE Documentation**: https://mne.tools/
- **Test Installation**: `python test_installation.py`

---

## ✨ Key Features Summary

✅ Multi-format EEG file support (.edf, .fif, .set, .vhdr, .bdf)  
✅ Comprehensive statistical analysis (12 metrics per channel)  
✅ Frequency band analysis (Delta to Gamma)  
✅ Automated artifact detection  
✅ Signal quality assessment  
✅ Multiple report formats (TXT, HTML, PNG)  
✅ Command-line and Python API  
✅ Batch processing support  
✅ Braindecode integration  
✅ Publication-ready visualizations  

---

**You're all set! Start analyzing your EEG data now! 🧠⚡**

For questions, check the documentation files or examine the source code.

Happy analyzing!
