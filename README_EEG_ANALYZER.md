# EEG File Analyzer and Report Generator

A comprehensive tool for analyzing EEG files and generating detailed reports. This system integrates with the Braindecode framework to provide in-depth analysis of EEG recordings.

## Features

### 📊 Comprehensive Analysis
- **Basic Information Extraction**: Channels, sampling rate, duration, file metadata
- **Channel Statistics**: Mean, std, variance, min, max, median, range, skewness, kurtosis, RMS
- **Frequency Band Analysis**: Power analysis in Delta, Theta, Alpha, Beta, and Gamma bands
- **Artifact Detection**: Identifies high amplitude channels, flat channels, and high-frequency noise
- **Signal Quality Assessment**: SNR calculation, data completeness, channel quality metrics

### 📝 Report Generation
- **Text Reports**: Comprehensive text-based analysis reports
- **HTML Reports**: Interactive HTML reports with tables and formatting
- **Visualizations**: 
  - Channel statistics plots
  - Frequency band power distribution
  - Relative power heatmaps

## Installation

### Prerequisites
Make sure you have the following dependencies installed:

```bash
pip install mne numpy pandas scipy matplotlib seaborn
```

### Supported File Formats
- EDF (.edf)
- FIF (.fif)
- EEGLAB (.set)
- BrainVision (.vhdr)
- BDF (.bdf)
- And other formats supported by MNE-Python

## Usage

### Command Line Interface

Basic usage:
```bash
python analyze_eeg.py <path_to_eeg_file>
```

With custom output directory:
```bash
python analyze_eeg.py data/sample.edf --output_dir ./my_reports
```

Skip visualization plots:
```bash
python analyze_eeg.py data/sample.edf --no-plots
```

### Python API

You can also use the analyzer programmatically:

```python
from eeg_analyzer import EEGAnalyzer, ReportGenerator

# Initialize analyzer
analyzer = EEGAnalyzer('path/to/your/eeg_file.edf')

# Run full analysis
results = analyzer.run_full_analysis()

# Generate reports
report_gen = ReportGenerator(results, output_dir='./reports')
report_gen.generate_full_report()
```

### Individual Analysis Components

```python
from eeg_analyzer import EEGAnalyzer

analyzer = EEGAnalyzer('path/to/file.edf')

# Get basic information
basic_info = analyzer.get_basic_info()

# Analyze channel statistics
stats = analyzer.analyze_channel_statistics()

# Analyze frequency bands
freq_bands = analyzer.analyze_frequency_bands()

# Detect artifacts
artifacts = analyzer.detect_artifacts()

# Assess signal quality
quality = analyzer.analyze_signal_quality()
```

## Output Files

The analyzer generates the following outputs:

```
eeg_reports/
├── eeg_analysis_report.txt      # Comprehensive text report
├── eeg_analysis_report.html     # Interactive HTML report
├── channel_statistics.png       # Channel statistics visualization
├── frequency_bands.png          # Frequency band power plot
└── relative_power_heatmap.png   # Relative power heatmap
```

## Analysis Details

### Frequency Bands
- **Delta**: 0.5 - 4 Hz
- **Theta**: 4 - 8 Hz
- **Alpha**: 8 - 13 Hz
- **Beta**: 13 - 30 Hz
- **Gamma**: 30 - 50 Hz

### Artifact Detection
The system automatically detects:
- **High Amplitude Channels**: Channels with unusually high signal variance
- **Flat Channels**: Channels with very low or no signal variation
- **High-Frequency Noise**: Channels with excessive power in high frequencies (>50 Hz)

### Signal Quality Metrics
- **SNR (Signal-to-Noise Ratio)**: Calculated in dB
- **Data Completeness**: Percentage of non-NaN values
- **Channel Quality Ratio**: Proportion of channels with acceptable signal quality

## Example Workflow

1. **Place your EEG file** in a directory (e.g., `data/my_recording.edf`)

2. **Run the analyzer**:
   ```bash
   python analyze_eeg.py data/my_recording.edf --output_dir results
   ```

3. **Review the reports**:
   - Open `results/eeg_analysis_report.html` in your web browser
   - Read `results/eeg_analysis_report.txt` for detailed text output
   - Examine the generated plots for visual insights

## Advanced Usage

### Batch Processing
You can create a script to process multiple files:

```python
import os
from eeg_analyzer import EEGAnalyzer, ReportGenerator

# Directory containing EEG files
data_dir = 'path/to/eeg/files'
output_base = 'batch_reports'

for filename in os.listdir(data_dir):
    if filename.endswith('.edf'):
        file_path = os.path.join(data_dir, filename)
        output_dir = os.path.join(output_base, os.path.splitext(filename)[0])
        
        # Analyze
        analyzer = EEGAnalyzer(file_path)
        results = analyzer.run_full_analysis()
        
        # Generate reports
        report_gen = ReportGenerator(results, output_dir=output_dir)
        report_gen.generate_full_report()
```

### Custom Analysis

```python
from eeg_analyzer import EEGAnalyzer
import numpy as np

analyzer = EEGAnalyzer('data/sample.edf')

# Access raw MNE object for custom processing
raw = analyzer.raw

# Apply custom preprocessing
raw.filter(l_freq=1.0, h_freq=40.0)

# Get preprocessed data
data = raw.get_data()

# Perform custom analysis
# ... your code here ...
```

## Integration with Braindecode

This analyzer is designed to work seamlessly with Braindecode datasets:

```python
from braindecode.datasets import MOABBDataset
from eeg_analyzer import EEGAnalyzer

# Load a Braindecode dataset
dataset = MOABBDataset(dataset_name="BNCI2014001", subject_ids=[1])

# Access the raw MNE object
raw = dataset.datasets[0].raw

# Analyze it directly
# (Save raw to file first if needed, or modify analyzer to accept MNE objects)
```

## Troubleshooting

### Common Issues

**Issue**: `FileNotFoundError`
- **Solution**: Check that the file path is correct and the file exists

**Issue**: `RuntimeError: Failed to load EEG file`
- **Solution**: Ensure the file format is supported and not corrupted

**Issue**: Memory errors with large files
- **Solution**: Use `preload=False` when initializing the analyzer for lazy loading:
  ```python
  analyzer = EEGAnalyzer('large_file.edf', preload=False)
  ```

## Contributing

Feel free to extend the analyzer with additional features:
- Additional frequency band definitions
- More sophisticated artifact detection algorithms
- Integration with machine learning models
- Real-time analysis capabilities

## License

This tool is part of the Braindecode project and follows the same BSD-3-Clause license.

## Contact

For issues or questions, please refer to the main Braindecode documentation.

---

**Happy Analyzing! 🧠⚡**
