"""
Test script to verify EEG Analyzer installation

This script checks if all required dependencies are installed
and the EEG analyzer modules can be imported correctly.
"""

import sys


def test_imports():
    """Test if all required modules can be imported."""
    print("Testing module imports...")
    print("-" * 60)
    
    modules_to_test = [
        ('mne', 'MNE-Python'),
        ('numpy', 'NumPy'),
        ('pandas', 'Pandas'),
        ('scipy', 'SciPy'),
        ('matplotlib', 'Matplotlib'),
        ('seaborn', 'Seaborn'),
    ]
    
    all_ok = True
    
    for module_name, display_name in modules_to_test:
        try:
            module = __import__(module_name)
            version = getattr(module, '__version__', 'unknown')
            print(f"✓ {display_name:20s} version {version}")
        except ImportError:
            print(f"✗ {display_name:20s} NOT INSTALLED")
            all_ok = False
    
    print("-" * 60)
    return all_ok


def test_eeg_analyzer():
    """Test if EEG analyzer modules can be imported."""
    print("\nTesting EEG Analyzer modules...")
    print("-" * 60)
    
    try:
        from eeg_analyzer import EEGAnalyzer, ReportGenerator
        print("✓ EEG Analyzer modules imported successfully")
        print(f"  - EEGAnalyzer: {EEGAnalyzer.__name__}")
        print(f"  - ReportGenerator: {ReportGenerator.__name__}")
        print("-" * 60)
        return True
    except ImportError as e:
        print(f"✗ Failed to import EEG Analyzer modules")
        print(f"  Error: {e}")
        print("-" * 60)
        return False


def test_functionality():
    """Test basic functionality with synthetic data."""
    print("\nTesting basic functionality...")
    print("-" * 60)
    
    try:
        import mne
        import numpy as np
        import tempfile
        import os
        from eeg_analyzer import EEGAnalyzer, ReportGenerator
        
        # Create synthetic EEG data
        print("Creating synthetic EEG data...")
        n_channels = 5
        n_times = 1000
        sfreq = 256
        
        info = mne.create_info(
            ch_names=[f'Ch{i+1}' for i in range(n_channels)],
            ch_types=['eeg'] * n_channels,
            sfreq=sfreq
        )
        
        # Generate random data
        data = np.random.randn(n_channels, n_times) * 1e-6
        raw = mne.io.RawArray(data, info, verbose=False)
        
        # Save to temporary file
        with tempfile.NamedTemporaryFile(suffix='.fif', delete=False) as tmp:
            tmp_path = tmp.name
        
        raw.save(tmp_path, overwrite=True, verbose=False)
        print(f"  ✓ Saved synthetic data to {tmp_path}")
        
        # Test analyzer
        print("Testing EEGAnalyzer...")
        analyzer = EEGAnalyzer(tmp_path, preload=True)
        print("  ✓ Analyzer initialized")
        
        # Test basic info
        info_result = analyzer.get_basic_info()
        print(f"  ✓ Basic info extracted ({info_result['n_channels']} channels)")
        
        # Test statistics
        stats = analyzer.analyze_channel_statistics()
        print(f"  ✓ Channel statistics computed ({len(stats)} channels)")
        
        # Test frequency bands
        freq_bands = analyzer.analyze_frequency_bands()
        print(f"  ✓ Frequency bands analyzed ({len(freq_bands)} channels)")
        
        # Test full analysis
        results = analyzer.run_full_analysis()
        print(f"  ✓ Full analysis completed")
        
        # Test report generation
        print("Testing ReportGenerator...")
        output_dir = tempfile.mkdtemp()
        report_gen = ReportGenerator(results, output_dir=output_dir)
        
        # Generate text report
        text_report = report_gen.generate_text_report()
        print(f"  ✓ Text report generated: {os.path.basename(text_report)}")
        
        # Generate HTML report
        html_report = report_gen.generate_html_report()
        print(f"  ✓ HTML report generated: {os.path.basename(html_report)}")
        
        # Clean up
        os.unlink(tmp_path)
        print(f"  ✓ Cleaned up temporary files")
        
        print("-" * 60)
        print("✓ All functionality tests passed!")
        print("-" * 60)
        return True
        
    except Exception as e:
        print(f"✗ Functionality test failed")
        print(f"  Error: {e}")
        import traceback
        traceback.print_exc()
        print("-" * 60)
        return False


def main():
    """Run all tests."""
    print("=" * 60)
    print("EEG ANALYZER - INSTALLATION TEST")
    print("=" * 60)
    print()
    
    # Test 1: Imports
    imports_ok = test_imports()
    
    if not imports_ok:
        print("\n" + "=" * 60)
        print("INSTALLATION INCOMPLETE")
        print("=" * 60)
        print("\nPlease install missing dependencies:")
        print("  pip install -r eeg_analyzer_requirements.txt")
        print("\nOr install individually:")
        print("  pip install mne numpy pandas scipy matplotlib seaborn")
        print()
        sys.exit(1)
    
    # Test 2: EEG Analyzer modules
    modules_ok = test_eeg_analyzer()
    
    if not modules_ok:
        print("\n" + "=" * 60)
        print("MODULE IMPORT FAILED")
        print("=" * 60)
        print("\nMake sure you're running this script from the")
        print("braindecode-master directory.")
        print()
        sys.exit(1)
    
    # Test 3: Functionality
    functionality_ok = test_functionality()
    
    # Final result
    print("\n" + "=" * 60)
    if imports_ok and modules_ok and functionality_ok:
        print("✓ ALL TESTS PASSED!")
        print("=" * 60)
        print("\nYour EEG Analyzer installation is working correctly!")
        print("\nNext steps:")
        print("  1. Read QUICKSTART.md for basic usage")
        print("  2. Try: python analyze_eeg.py <your_eeg_file>")
        print("  3. Check examples/eeg_analysis_example.py for advanced usage")
        print()
        sys.exit(0)
    else:
        print("✗ SOME TESTS FAILED")
        print("=" * 60)
        print("\nPlease review the errors above and fix the issues.")
        print()
        sys.exit(1)


if __name__ == '__main__':
    main()
