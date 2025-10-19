"""
Artify Studio Configuration Module

This module handles application configuration, settings management,
and provides default values for the Artify Studio application.
"""

import os
import json
import yaml
from pathlib import Path
from typing import Dict, Any, Optional
from dataclasses import dataclass, asdict


@dataclass
class AppSettings:
    """Application settings data class."""

    # Theme settings
    theme: str = "dark"
    primary_color: str = "#2196F3"
    secondary_color: str = "#FFC107"
    background_color: str = "#263238"
    text_color: str = "#FFFFFF"

    # Output settings
    output_directory: str = "output"
    default_format: str = "PNG"
    default_quality: int = 95
    auto_save: bool = True

    # Processing settings
    default_resolution: str = "1920x1080"
    max_file_size: int = 50 * 1024 * 1024  # 50MB
    supported_formats: list = None

    # UI settings
    window_width: int = 1200
    window_height: int = 800
    show_preview: bool = True
    preview_quality: str = "medium"

    # Performance settings
    max_workers: int = 4
    cache_enabled: bool = True
    cache_directory: str = ".cache"

    def __post_init__(self):
        """Initialize default values for mutable fields."""
        if self.supported_formats is None:
            self.supported_formats = [
                "PNG", "JPEG", "JPG", "BMP", "TIFF", "WEBP"
            ]


class ConfigManager:
    """Configuration manager for Artify Studio."""

    def __init__(self, config_file: str = "config/app_config.yaml"):
        """Initialize configuration manager.

        Args:
            config_file: Path to the configuration file
        """
        self.config_file = Path(config_file)
        self.settings = AppSettings()
        self._load_config()

    def _load_config(self) -> None:
        """Load configuration from file if it exists."""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r', encoding='utf-8') as file:
                    if self.config_file.suffix.lower() in ['.yaml', '.yml']:
                        config_data = yaml.safe_load(file)
                    elif self.config_file.suffix.lower() == '.json':
                        config_data = json.load(file)
                    else:
                        return  # Unknown format, use defaults

                    if config_data:
                        # Update settings with loaded configuration
                        for key, value in config_data.items():
                            if hasattr(self.settings, key):
                                setattr(self.settings, key, value)

            except Exception as e:
                print(f"Warning: Could not load config file: {e}")
                # Use default settings if config file is corrupted

    def save_config(self) -> bool:
        """Save current configuration to file.

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Ensure config directory exists
            self.config_file.parent.mkdir(parents=True, exist_ok=True)

            # Convert settings to dictionary
            config_data = asdict(self.settings)

            # Save based on file extension
            with open(self.config_file, 'w', encoding='utf-8') as file:
                if self.config_file.suffix.lower() in ['.yaml', '.yml']:
                    yaml.dump(config_data, file, default_flow_style=False, indent=2)
                elif self.config_file.suffix.lower() == '.json':
                    json.dump(config_data, file, indent=2, ensure_ascii=False)
                else:
                    return False  # Unsupported format

            return True

        except Exception as e:
            print(f"Error saving config: {e}")
            return False

    def get_setting(self, key: str, default: Any = None) -> Any:
        """Get a specific setting value.

        Args:
            key: Setting key name
            default: Default value if key not found

        Returns:
            Setting value or default
        """
        return getattr(self.settings, key, default)

    def set_setting(self, key: str, value: Any) -> bool:
        """Set a specific setting value.

        Args:
            key: Setting key name
            value: New value

        Returns:
            bool: True if successful, False otherwise
        """
        try:
            if hasattr(self.settings, key):
                setattr(self.settings, key, value)
                return True
            return False
        except Exception:
            return False

    def reset_to_defaults(self) -> None:
        """Reset all settings to default values."""
        self.settings = AppSettings()

    def get_output_path(self, filename: str) -> Path:
        """Get full output path for a file.

        Args:
            filename: Output filename

        Returns:
            Full path for the output file
        """
        output_dir = Path(self.settings.output_directory)
        output_dir.mkdir(parents=True, exist_ok=True)
        return output_dir / filename

    def is_format_supported(self, file_extension: str) -> bool:
        """Check if file format is supported.

        Args:
            file_extension: File extension (e.g., 'png', 'jpg')

        Returns:
            True if supported, False otherwise
        """
        return file_extension.upper() in self.settings.supported_formats

    def get_cache_directory(self) -> Path:
        """Get cache directory path.

        Returns:
            Path to cache directory
        """
        cache_dir = Path(self.settings.cache_directory)
        cache_dir.mkdir(parents=True, exist_ok=True)
        return cache_dir


# Global configuration instance
config_manager = ConfigManager()


def get_config() -> ConfigManager:
    """Get the global configuration manager instance.

    Returns:
        ConfigManager instance
    """
    return config_manager


def get_settings() -> AppSettings:
    """Get current application settings.

    Returns:
        AppSettings instance
    """
    return config_manager.settings


def save_config() -> bool:
    """Save current configuration.

    Returns:
        True if successful, False otherwise
    """
    return config_manager.save_config()


# Default configuration values
DEFAULT_CONFIG = {
    "theme": "dark",
    "output_directory": "output",
    "default_format": "PNG",
    "default_quality": 95,
    "default_resolution": "1920x1080",
    "max_file_size": 50 * 1024 * 1024,
    "window_width": 1200,
    "window_height": 800,
    "max_workers": 4,
    "cache_enabled": True,
}