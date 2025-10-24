# EEG File Analyzer - Complete System Documentation

## 📦 What Has Been Created

A comprehensive EEG file analysis and reporting system integrated into your Braindecode project.

### File Structure

```
braindecode-master/
├── eeg_analyzer/                    # Main analyzer package
│   ├── __init__.py                 # Package initialization
│   ├── analyzer.py                 # Core EEG analysis engine (321 lines)
│   └── report_generator.py         # Report generation module (438 lines)
│
├── analyze_eeg.py                  # Command-line interface (107 lines)
├── examples/
│   └── eeg_analysis_example.py     # Usage examples (295 lines)
│
├── README_EEG_ANALYZER.md          # Full documentation
├── QUICKSTART.md                   # Quick start guide
└── eeg_analyzer_requirements.txt   # Dependencies
```

## 🎯 Key Features

### 1. **EEGAnalyzer Class** (`eeg_analyzer/analyzer.py`)

**Capabilities:**
- ✅ Loads multiple EEG file formats (.edf, .fif, .set, .vhdr, .bdf)
- ✅ Extracts basic recording information
- ✅ Computes comprehensive channel statistics
- ✅ Performs frequency band analysis (Delta, Theta, Alpha, Beta, Gamma)
- ✅ Detects artifacts (high amplitude, flat channels, noise)
- ✅ Assesses overall signal quality (SNR, completeness)

**Main Methods:**
```python
analyzer = EEGAnalyzer('file.edf')

# Individual analyses
analyzer.get_basic_info()                    # Basic recording info
analyzer.analyze_channel_statistics()         # Stats per channel
analyzer.analyze_frequency_bands()            # Power in frequency bands
analyzer.detect_artifacts()                   # Artifact detection
analyzer.analyze_signal_quality()             # Quality metrics

# All-in-one
analyzer.run_full_analysis()                 # Run everything
```

### 2. **ReportGenerator Class** (`eeg_analyzer/report_generator.py`)

**Capabilities:**
- ✅ Generates formatted text reports
- ✅ Creates interactive HTML reports with tables
- ✅ Produces publication-quality visualizations
- ✅ Organizes outputs in structured directories

**Main Methods:**
```python
report_gen = ReportGenerator(results, output_dir='./reports')

# Individual report types
report_gen.generate_text_report()            # TXT report
report_gen.generate_html_report()            # HTML report
report_gen.generate_visualizations()         # PNG plots

# All-in-one
report_gen.generate_full_report()            # Generate everything
```

### 3. **Command-Line Interface** (`analyze_eeg.py`)

**Usage:**
```bash
# Basic usage
python analyze_eeg.py your_file.edf

# Custom output directory
python analyze_eeg.py your_file.edf --output_dir my_reports

# Skip visualizations (faster)
python analyze_eeg.py your_file.edf --no-plots
```

## 📊 Analysis Components

### Basic Information
- File metadata (name, path, date)
- Channel count and names
- Sampling rate
- Recording duration
- Channel types
- Filter settings

### Channel Statistics (12 metrics per channel)
1. Mean
2. Standard deviation
3. Variance
4. Minimum value
5. Maximum value
6. Median
7. Range (max - min)
8. Skewness
9. Kurtosis
10. RMS (Root Mean Square)
11. Zero crossings
12. Channel type

### Frequency Band Analysis
| Band | Range | Associated State |
|------|-------|------------------|
| Delta | 0.5-4 Hz | Deep sleep |
| Theta | 4-8 Hz | Drowsiness, meditation |
| Alpha | 8-13 Hz | Relaxed wakefulness |
| Beta | 13-30 Hz | Active thinking |
| Gamma | 30-50 Hz | High-level cognition |

For each band and channel:
- Absolute power
- Relative power (percentage)

### Artifact Detection
- **High Amplitude Channels**: Channels with excessive signal variance
- **Flat Channels**: Dead or disconnected electrodes
- **High-Frequency Noise**: Power line interference or movement artifacts

### Signal Quality Metrics
- **SNR**: Signal-to-Noise Ratio in decibels
- **Data Completeness**: Percentage of valid (non-NaN) samples
- **Channel Quality Ratio**: Proportion of good channels
- **Good/Bad Channel Counts**: Channel-level quality assessment

## 📈 Generated Reports

### 1. Text Report (`eeg_analysis_report.txt`)
- Complete analysis in plain text format
- Easy to read and parse
- ~80 character width for terminal viewing
- Includes all statistics and findings

### 2. HTML Report (`eeg_analysis_report.html`)
- Interactive web-based report
- Formatted tables with color coding
- Quality indicators (green=good, red=warning)
- Responsive design
- Can be shared via email or web

### 3. Visualizations

**channel_statistics.png**
- Bar plots of mean and std per channel
- Identifies outlier channels visually

**frequency_bands.png**
- Grouped bar chart of power across bands
- Compare spectral content across channels

**relative_power_heatmap.png**
- Color-coded heatmap of relative power
- Shows spectral patterns across recording

## 🔧 Technical Details

### Supported File Formats
- **EDF** (.edf): European Data Format - most common
- **FIF** (.fif): Neuromag/Elekta MEG format
- **EEGLAB** (.set): MATLAB-based EEGLAB format
- **BrainVision** (.vhdr): Brain Products format
- **BDF** (.bdf): Biosemi Data Format
- **Auto-detection**: Attempts to load unknown formats

### Dependencies
```
mne >= 1.0.0          # EEG/MEG data handling
numpy >= 1.20.0       # Numerical computations
pandas >= 1.3.0       # Data analysis and tables
scipy >= 1.7.0        # Signal processing
matplotlib >= 3.4.0   # Plotting
seaborn >= 0.11.0     # Statistical visualizations
```

### Performance
- **Small files (<100MB)**: ~5-30 seconds
- **Medium files (100MB-1GB)**: ~30-120 seconds
- **Large files (>1GB)**: Use `preload=False` for memory efficiency

### Memory Usage
- With `preload=True`: ~2-3x file size in RAM
- With `preload=False`: Minimal RAM, slower processing

## 💻 Usage Examples

### Example 1: Quick Analysis
```python
from eeg_analyzer import EEGAnalyzer, ReportGenerator

# One-liner for complete analysis
analyzer = EEGAnalyzer('recording.edf')
ReportGenerator(
    analyzer.run_full_analysis()
).generate_full_report()
```

### Example 2: Targeted Analysis
```python
analyzer = EEGAnalyzer('recording.edf')

# Only frequency analysis
freq_bands = analyzer.analyze_frequency_bands()
print(freq_bands[['channel', 'Alpha_power', 'Beta_power']])
```

### Example 3: Quality Check
```python
analyzer = EEGAnalyzer('recording.edf')

# Quick quality assessment
quality = analyzer.analyze_signal_quality()
artifacts = analyzer.detect_artifacts()

print(f"SNR: {quality['overall_snr']:.2f} dB")
print(f"Bad channels: {len(artifacts['flat_channels'])}")
```

### Example 4: Batch Processing
```python
import os
from eeg_analyzer import EEGAnalyzer, ReportGenerator

for filename in os.listdir('eeg_data'):
    if filename.endswith('.edf'):
        analyzer = EEGAnalyzer(f'eeg_data/{filename}')
        results = analyzer.run_full_analysis()
        
        ReportGenerator(
            results,
            output_dir=f'reports/{filename[:-4]}'
        ).generate_full_report()
```

### Example 5: Integration with Braindecode
```python
from braindecode.datasets import MOABBDataset
from eeg_analyzer import EEGAnalyzer
import tempfile

# Load Braindecode dataset
dataset = MOABBDataset(dataset_name="BNCI2014001", subject_ids=[1])
raw = dataset.datasets[0].raw

# Save to temp file for analysis
with tempfile.NamedTemporaryFile(suffix='.fif', delete=False) as tmp:
    raw.save(tmp.name)
    analyzer = EEGAnalyzer(tmp.name)
    results = analyzer.run_full_analysis()
```

## 📁 Output Structure

After running the analyzer, you'll get:

```
eeg_reports/
├── eeg_analysis_report.txt          # Text report
├── eeg_analysis_report.html         # HTML report
├── channel_statistics.png           # Channel metrics plot
├── frequency_bands.png              # Frequency analysis plot
└── relative_power_heatmap.png       # Power distribution heatmap
```

## 🎨 Customization

### Custom Output Directory
```python
ReportGenerator(results, output_dir='./my_custom_reports')
```

### Custom Report Filenames
```python
report_gen = ReportGenerator(results)
report_gen.generate_text_report('my_report.txt')
report_gen.generate_html_report('my_report.html')
```

### Skip Visualizations
```bash
python analyze_eeg.py file.edf --no-plots
```

### Custom Analysis
```python
# Access raw MNE object for custom processing
analyzer = EEGAnalyzer('file.edf')
raw = analyzer.raw

# Apply custom filters
raw.filter(l_freq=1.0, h_freq=40.0)

# Custom computations
data = raw.get_data()
# ... your analysis ...
```

## 🔬 Scientific Use Cases

1. **Pre-processing Quality Control**
   - Verify data integrity before analysis
   - Identify bad channels for exclusion
   - Assess need for artifact removal

2. **Dataset Characterization**
   - Document recording parameters
   - Compare signal properties across subjects
   - Generate supplementary materials for papers

3. **Batch Processing**
   - Analyze multiple recordings automatically
   - Generate consistent reports for all data
   - Track quality metrics across studies

4. **Teaching and Learning**
   - Demonstrate EEG signal properties
   - Visualize frequency band characteristics
   - Explore artifact types

## 🚨 Error Handling

The system handles common errors gracefully:

```python
try:
    analyzer = EEGAnalyzer('file.edf')
    results = analyzer.run_full_analysis()
except FileNotFoundError:
    print("File not found")
except RuntimeError as e:
    print(f"Failed to load: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## 📊 Example Output

### Console Output
```
================================================================================
Running comprehensive EEG analysis...
  - Extracting basic information...
  - Computing channel statistics...
  - Analyzing frequency bands...
  - Detecting artifacts...
  - Assessing signal quality...
Analysis complete!
Generating comprehensive report...
Text report generated: ./eeg_reports/eeg_analysis_report.txt
HTML report generated: ./eeg_reports/eeg_analysis_report.html
Plot saved: ./eeg_reports/channel_statistics.png
Plot saved: ./eeg_reports/frequency_bands.png
Plot saved: ./eeg_reports/relative_power_heatmap.png

All reports generated successfully in: ./eeg_reports
================================================================================
```

### Sample Text Report Excerpt
```
================================================================================
EEG ANALYSIS REPORT
================================================================================
Generated: 2025-10-24 14:30:45
================================================================================

BASIC INFORMATION
--------------------------------------------------------------------------------
File: sample_recording.edf
Number of Channels: 32
Sampling Rate: 512.0 Hz
Duration: 600.00 seconds
Total Samples: 307200

SIGNAL QUALITY ASSESSMENT
--------------------------------------------------------------------------------
Overall SNR: 45.23 dB
Data Completeness: 100.00%
Good Channels: 30 / 32
Bad Channels: 2
Channel Quality Ratio: 93.75%
...
```

## 🎓 Learning Resources

1. **Quick Start**: Read `QUICKSTART.md`
2. **Full Documentation**: Read `README_EEG_ANALYZER.md`
3. **Examples**: Study `examples/eeg_analysis_example.py`
4. **Code**: Explore `eeg_analyzer/analyzer.py` and `eeg_analyzer/report_generator.py`

## 🔗 Integration Points

This analyzer integrates with:
- **Braindecode**: Use with dataset objects
- **MNE-Python**: Direct access to Raw objects
- **NumPy/Pandas**: Export data for custom analysis
- **Matplotlib**: Extend visualizations
- **Jupyter**: Interactive analysis in notebooks

## 🎯 Next Steps

1. **Try it out**:
   ```bash
   python analyze_eeg.py path/to/your/file.edf
   ```

2. **Explore examples**:
   - Check `examples/eeg_analysis_example.py`
   - Uncomment and run different examples

3. **Customize**:
   - Modify frequency band definitions
   - Add custom statistics
   - Create new visualizations

4. **Integrate**:
   - Use with your existing Braindecode workflows
   - Add to preprocessing pipelines
   - Generate batch reports for studies

## 📞 Support

For questions or issues:
1. Check the documentation files
2. Review the example scripts
3. Examine the source code comments
4. Refer to MNE-Python documentation

---

**System Created**: October 2025
**Total Lines of Code**: ~1,400
**Files Created**: 7
**Status**: ✅ Ready to use!

Happy analyzing! 🧠⚡
