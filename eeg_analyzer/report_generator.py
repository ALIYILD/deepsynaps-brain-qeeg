"""
Report Generator for EEG Analysis

This module generates comprehensive reports from EEG analysis results.
"""

import os
from datetime import datetime
from typing import Dict, Optional

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


class ReportGenerator:
    """
    Generate comprehensive reports from EEG analysis results.
    
    Parameters
    ----------
    analysis_results : dict
        Dictionary containing analysis results from EEGAnalyzer
    output_dir : str, optional
        Directory to save reports (default: './reports')
    """
    
    def __init__(self, analysis_results: Dict, output_dir: str = './reports'):
        """Initialize the report generator."""
        self.results = analysis_results
        self.output_dir = output_dir
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Set plotting style
        sns.set_style("whitegrid")
        plt.rcParams['figure.figsize'] = (12, 8)
    
    def generate_text_report(self, filename: str = 'eeg_analysis_report.txt') -> str:
        """
        Generate a comprehensive text report.
        
        Parameters
        ----------
        filename : str
            Name of the output text file
            
        Returns
        -------
        str
            Path to the generated report
        """
        report_path = os.path.join(self.output_dir, filename)
        
        with open(report_path, 'w', encoding='utf-8') as f:
            # Header
            f.write("=" * 80 + "\n")
            f.write("EEG ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("=" * 80 + "\n\n")
            
            # Basic Information
            if 'basic_info' in self.results:
                f.write("BASIC INFORMATION\n")
                f.write("-" * 80 + "\n")
                info = self.results['basic_info']
                f.write(f"File: {info.get('file_name', 'N/A')}\n")
                f.write(f"Number of Channels: {info.get('n_channels', 'N/A')}\n")
                f.write(f"Sampling Rate: {info.get('sampling_rate', 'N/A')} Hz\n")
                f.write(f"Duration: {info.get('duration_seconds', 'N/A'):.2f} seconds\n")
                f.write(f"Total Samples: {info.get('n_samples', 'N/A')}\n")
                f.write(f"Highpass Filter: {info.get('highpass', 'N/A')} Hz\n")
                f.write(f"Lowpass Filter: {info.get('lowpass', 'N/A')} Hz\n")
                
                if 'channel_names' in info:
                    f.write(f"\nChannels ({len(info['channel_names'])}):\n")
                    for i, ch in enumerate(info['channel_names'], 1):
                        f.write(f"  {i:2d}. {ch}\n")
                f.write("\n")
            
            # Signal Quality
            if 'signal_quality' in self.results:
                f.write("\nSIGNAL QUALITY ASSESSMENT\n")
                f.write("-" * 80 + "\n")
                quality = self.results['signal_quality']
                f.write(f"Overall SNR: {quality.get('overall_snr', 'N/A'):.2f} dB\n")
                f.write(f"Data Completeness: {quality.get('data_completeness', 0) * 100:.2f}%\n")
                f.write(f"Good Channels: {quality.get('n_channels_good', 'N/A')} / "
                       f"{quality.get('n_channels_analyzed', 'N/A')}\n")
                f.write(f"Bad Channels: {quality.get('n_channels_bad', 'N/A')}\n")
                f.write(f"Channel Quality Ratio: {quality.get('channel_quality_ratio', 0) * 100:.2f}%\n")
                f.write("\n")
            
            # Artifact Detection
            if 'artifacts' in self.results:
                f.write("\nARTIFACT DETECTION\n")
                f.write("-" * 80 + "\n")
                artifacts = self.results['artifacts']
                
                f.write(f"High Amplitude Channels: {len(artifacts.get('high_amplitude_channels', []))}\n")
                for ch_info in artifacts.get('high_amplitude_channels', []):
                    f.write(f"  - {ch_info['channel']}: std={ch_info['std']:.6f}, "
                           f"max_amp={ch_info['max_amplitude']:.6f}\n")
                
                f.write(f"\nFlat Channels: {len(artifacts.get('flat_channels', []))}\n")
                for ch_info in artifacts.get('flat_channels', []):
                    f.write(f"  - {ch_info['channel']}: std={ch_info['std']:.6e}\n")
                
                f.write(f"\nHigh-Frequency Noise Channels: {len(artifacts.get('high_frequency_noise', []))}\n")
                for ch_info in artifacts.get('high_frequency_noise', []):
                    f.write(f"  - {ch_info['channel']}: power={ch_info['high_freq_power']:.6e}\n")
                f.write("\n")
            
            # Channel Statistics Summary
            if 'channel_statistics' in self.results:
                f.write("\nCHANNEL STATISTICS SUMMARY\n")
                f.write("-" * 80 + "\n")
                stats_df = self.results['channel_statistics']
                
                # Summary statistics across all channels
                f.write("Mean Statistics Across All Channels:\n")
                numeric_cols = stats_df.select_dtypes(include=[np.number]).columns
                for col in numeric_cols:
                    f.write(f"  {col}: mean={stats_df[col].mean():.6e}, "
                           f"std={stats_df[col].std():.6e}\n")
                f.write("\n")
            
            # Frequency Band Analysis
            if 'frequency_bands' in self.results:
                f.write("\nFREQUENCY BAND ANALYSIS\n")
                f.write("-" * 80 + "\n")
                bands_df = self.results['frequency_bands']
                
                bands = ['Delta', 'Theta', 'Alpha', 'Beta', 'Gamma']
                f.write("Average Power Across All Channels:\n")
                for band in bands:
                    power_col = f'{band}_power'
                    rel_col = f'{band}_relative'
                    if power_col in bands_df.columns:
                        f.write(f"  {band} ({power_col}): "
                               f"mean={bands_df[power_col].mean():.6e}, "
                               f"std={bands_df[power_col].std():.6e}\n")
                        if rel_col in bands_df.columns:
                            f.write(f"    Relative: {bands_df[rel_col].mean() * 100:.2f}%\n")
                f.write("\n")
            
            # Footer
            f.write("=" * 80 + "\n")
            f.write("END OF REPORT\n")
            f.write("=" * 80 + "\n")
        
        print(f"Text report generated: {report_path}")
        return report_path
    
    def generate_html_report(self, filename: str = 'eeg_analysis_report.html') -> str:
        """
        Generate an HTML report with tables and visualizations.
        
        Parameters
        ----------
        filename : str
            Name of the output HTML file
            
        Returns
        -------
        str
            Path to the generated report
        """
        report_path = os.path.join(self.output_dir, filename)
        
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>EEG Analysis Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 20px;
            background-color: #f5f5f5;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background-color: white;
            padding: 30px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            border-bottom: 2px solid #95a5a6;
            padding-bottom: 5px;
            margin-top: 30px;
        }}
        h3 {{
            color: #7f8c8d;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
        }}
        th, td {{
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background-color: #3498db;
            color: white;
        }}
        tr:nth-child(even) {{
            background-color: #f2f2f2;
        }}
        .metric {{
            background-color: #ecf0f1;
            padding: 15px;
            margin: 10px 0;
            border-left: 4px solid #3498db;
        }}
        .warning {{
            background-color: #ffe6e6;
            border-left: 4px solid #e74c3c;
        }}
        .good {{
            background-color: #e6ffe6;
            border-left: 4px solid #2ecc71;
        }}
        .timestamp {{
            color: #7f8c8d;
            font-style: italic;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>EEG Analysis Report</h1>
        <p class="timestamp">Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
"""
        
        # Basic Information
        if 'basic_info' in self.results:
            info = self.results['basic_info']
            html_content += """
        <h2>Basic Information</h2>
        <div class="metric">
"""
            html_content += f"            <p><strong>File:</strong> {info.get('file_name', 'N/A')}</p>\n"
            html_content += f"            <p><strong>Number of Channels:</strong> {info.get('n_channels', 'N/A')}</p>\n"
            html_content += f"            <p><strong>Sampling Rate:</strong> {info.get('sampling_rate', 'N/A')} Hz</p>\n"
            html_content += f"            <p><strong>Duration:</strong> {info.get('duration_seconds', 0):.2f} seconds</p>\n"
            html_content += f"            <p><strong>Total Samples:</strong> {info.get('n_samples', 'N/A')}</p>\n"
            html_content += """
        </div>
"""
        
        # Signal Quality
        if 'signal_quality' in self.results:
            quality = self.results['signal_quality']
            quality_class = 'good' if quality.get('channel_quality_ratio', 0) > 0.8 else 'warning'
            html_content += f"""
        <h2>Signal Quality Assessment</h2>
        <div class="metric {quality_class}">
            <p><strong>Overall SNR:</strong> {quality.get('overall_snr', 'N/A'):.2f} dB</p>
            <p><strong>Data Completeness:</strong> {quality.get('data_completeness', 0) * 100:.2f}%</p>
            <p><strong>Good Channels:</strong> {quality.get('n_channels_good', 'N/A')} / {quality.get('n_channels_analyzed', 'N/A')}</p>
            <p><strong>Channel Quality Ratio:</strong> {quality.get('channel_quality_ratio', 0) * 100:.2f}%</p>
        </div>
"""
        
        # Channel Statistics
        if 'channel_statistics' in self.results:
            stats_df = self.results['channel_statistics']
            html_content += """
        <h2>Channel Statistics</h2>
"""
            html_content += stats_df.to_html(index=False, classes='dataframe')
        
        # Frequency Bands
        if 'frequency_bands' in self.results:
            bands_df = self.results['frequency_bands']
            html_content += """
        <h2>Frequency Band Analysis</h2>
"""
            html_content += bands_df.to_html(index=False, classes='dataframe')
        
        # Artifacts
        if 'artifacts' in self.results:
            artifacts = self.results['artifacts']
            n_artifacts = (len(artifacts.get('high_amplitude_channels', [])) +
                          len(artifacts.get('flat_channels', [])) +
                          len(artifacts.get('high_frequency_noise', [])))
            
            artifact_class = 'warning' if n_artifacts > 0 else 'good'
            html_content += f"""
        <h2>Artifact Detection</h2>
        <div class="metric {artifact_class}">
            <p><strong>Total Artifacts Detected:</strong> {n_artifacts}</p>
            <p><strong>High Amplitude Channels:</strong> {len(artifacts.get('high_amplitude_channels', []))}</p>
            <p><strong>Flat Channels:</strong> {len(artifacts.get('flat_channels', []))}</p>
            <p><strong>High-Frequency Noise:</strong> {len(artifacts.get('high_frequency_noise', []))}</p>
        </div>
"""
        
        html_content += """
    </div>
</body>
</html>
"""
        
        with open(report_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"HTML report generated: {report_path}")
        return report_path
    
    def generate_visualizations(self) -> list:
        """
        Generate visualization plots and save them.
        
        Returns
        -------
        list
            List of paths to generated plot files
        """
        plot_paths = []
        
        # Channel Statistics Plot
        if 'channel_statistics' in self.results:
            stats_df = self.results['channel_statistics']
            
            # Plot 1: Channel Means and Std
            fig, axes = plt.subplots(2, 1, figsize=(14, 10))
            
            axes[0].bar(range(len(stats_df)), stats_df['mean'])
            axes[0].set_xlabel('Channel Index')
            axes[0].set_ylabel('Mean')
            axes[0].set_title('Mean Signal Value per Channel')
            axes[0].grid(True, alpha=0.3)
            
            axes[1].bar(range(len(stats_df)), stats_df['std'])
            axes[1].set_xlabel('Channel Index')
            axes[1].set_ylabel('Standard Deviation')
            axes[1].set_title('Signal Standard Deviation per Channel')
            axes[1].grid(True, alpha=0.3)
            
            plt.tight_layout()
            plot_path = os.path.join(self.output_dir, 'channel_statistics.png')
            plt.savefig(plot_path, dpi=300, bbox_inches='tight')
            plt.close()
            plot_paths.append(plot_path)
            print(f"Plot saved: {plot_path}")
        
        # Frequency Band Plot
        if 'frequency_bands' in self.results:
            bands_df = self.results['frequency_bands']
            
            # Plot 2: Frequency Band Powers
            fig, ax = plt.subplots(figsize=(14, 8))
            
            bands = ['Delta', 'Theta', 'Alpha', 'Beta', 'Gamma']
            x = np.arange(len(bands_df))
            width = 0.15
            
            for i, band in enumerate(bands):
                power_col = f'{band}_power'
                if power_col in bands_df.columns:
                    ax.bar(x + i * width, bands_df[power_col], width, label=band)
            
            ax.set_xlabel('Channel Index')
            ax.set_ylabel('Power')
            ax.set_title('Frequency Band Power Distribution Across Channels')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            plt.tight_layout()
            plot_path = os.path.join(self.output_dir, 'frequency_bands.png')
            plt.savefig(plot_path, dpi=300, bbox_inches='tight')
            plt.close()
            plot_paths.append(plot_path)
            print(f"Plot saved: {plot_path}")
            
            # Plot 3: Relative Power Heatmap
            fig, ax = plt.subplots(figsize=(12, 10))
            
            rel_cols = [f'{band}_relative' for band in bands if f'{band}_relative' in bands_df.columns]
            if rel_cols:
                heatmap_data = bands_df[rel_cols].T
                heatmap_data.index = [col.replace('_relative', '') for col in rel_cols]
                
                sns.heatmap(heatmap_data, annot=False, cmap='YlOrRd', ax=ax, cbar_kws={'label': 'Relative Power'})
                ax.set_xlabel('Channel Index')
                ax.set_ylabel('Frequency Band')
                ax.set_title('Relative Power Heatmap')
                
                plt.tight_layout()
                plot_path = os.path.join(self.output_dir, 'relative_power_heatmap.png')
                plt.savefig(plot_path, dpi=300, bbox_inches='tight')
                plt.close()
                plot_paths.append(plot_path)
                print(f"Plot saved: {plot_path}")
        
        return plot_paths
    
    def generate_full_report(self) -> Dict[str, str]:
        """
        Generate all reports and visualizations.
        
        Returns
        -------
        dict
            Dictionary with paths to all generated files
        """
        print("Generating comprehensive report...")
        
        outputs = {}
        
        # Generate text report
        outputs['text_report'] = self.generate_text_report()
        
        # Generate HTML report
        outputs['html_report'] = self.generate_html_report()
        
        # Generate visualizations
        outputs['plots'] = self.generate_visualizations()
        
        print(f"\nAll reports generated successfully in: {self.output_dir}")
        
        return outputs
