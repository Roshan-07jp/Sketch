# Artify Studio - Modular Architecture Design

## 🎯 Overview

This document outlines the comprehensive modular architecture for Artify Studio, a Python-based image transformation application. The architecture follows SOLID principles, implements clean architecture patterns, and supports material design UI requirements.

## 🏗️ Core Architecture Components

### 1. Main Application Controller (`AppController`)

```mermaid
classDiagram
    class AppController {
        +ConfigManager config
        +NavigationManager navigation
        +ScreenManager screen_manager
        +EventBus event_bus
        +PluginManager plugin_manager
        +AppState state
        +initialize() bool
        +run() int
        +shutdown() None
        +handle_error(error: Exception) None
        +get_component(component_name: str) Any
    }

    class AppState {
        +current_screen: str
        +current_image: Optional[Image]
        +conversion_history: List[ConversionRecord]
        +settings: AppSettings
        +is_processing: bool
        +update_state(key: str, value: Any) None
        +get_state(key: str) Any
        +reset() None
    }

    AppController *-- AppState
    AppController *-- ConfigManager
    AppController *-- NavigationManager
    AppController *-- ScreenManager
    AppController *-- EventBus
```

**Key Responsibilities:**
- Application lifecycle management
- Component initialization and coordination
- Global error handling
- State management
- Plugin system coordination

**Method Signatures:**
```python
class AppController:
    def __init__(self, config_file: str = "config/app_config.yaml"):
        """Initialize the main application controller."""

    def initialize(self) -> bool:
        """Initialize all application components. Returns True if successful."""

    def run(self) -> int:
        """Start the main application loop. Returns exit code."""

    def shutdown(self) -> None:
        """Clean shutdown of all components."""

    def handle_error(self, error: Exception) -> None:
        """Handle application-level errors."""

    def get_component(self, component_name: str) -> Any:
        """Get a specific component instance by name."""
```

### 2. Navigation System Architecture

```mermaid
classDiagram
    class NavigationManager {
        +ScreenStack screen_stack
        +DrawerMenu drawer
        +BottomNavigationBar bottom_nav
        +navigate_to(screen_name: str, data: Dict) None
        +go_back() bool
        +open_drawer() None
        +close_drawer() None
        +get_current_screen() BaseScreen
        +get_navigation_history() List[str]
    }

    class ScreenStack {
        +screens: List[BaseScreen]
        +push(screen: BaseScreen) None
        +pop() Optional[BaseScreen]
        +peek() Optional[BaseScreen]
        +clear() None
        +size() int
    }

    class DrawerMenu {
        +items: List[DrawerItem]
        +is_open: bool
        +toggle() None
        +add_item(item: DrawerItem) None
        +remove_item(item_id: str) None
    }

    class BottomNavigationBar {
        +items: List[NavItem]
        +active_item: str
        +set_active(item_id: str) None
        +add_item(item: NavItem) None
    }

    NavigationManager *-- ScreenStack
    NavigationManager *-- DrawerMenu
    NavigationManager *-- BottomNavigationBar
```

**Navigation Flow:**
```mermaid
graph TD
    A[App Start] --> B[Splash Screen]
    B --> C[Home Screen]
    C --> D[Conversion Selection]
    D --> E[Processing Screen]
    E --> F[Preview Screen]
    F --> G[Save/Share Options]
    C --> H[Gallery Screen]
    C --> I[Settings Screen]
    C --> J[Profile Screen]
```

### 3. Screen Management System

```mermaid
classDiagram
    class ScreenManager {
        +screen_factory: ScreenFactory
        +active_screen: BaseScreen
        +screen_cache: Dict[str, BaseScreen]
        +show_screen(screen_name: str, data: Dict) None
        +hide_screen() None
        +preload_screen(screen_name: str) None
        +clear_cache() None
        +get_screen(screen_name: str) BaseScreen
    }

    class BaseScreen {
        <<abstract>>
        +name: str
        +widgets: List[Widget]
        +layout: Layout
        +on_show(data: Dict) None
        +on_hide() None
        +on_resize(width: int, height: int) None
        +handle_event(event: Event) bool
        +render() None
        +update() None
    }

    class ScreenFactory {
        +screen_registry: Dict[str, Type[BaseScreen]]
        +register_screen(name: str, screen_class: Type) None
        +create_screen(name: str, **kwargs) BaseScreen
        +get_available_screens() List[str]
    }

    ScreenManager *-- BaseScreen
    ScreenManager *-- ScreenFactory

    BaseScreen <|-- SplashScreen
    BaseScreen <|-- HomeScreen
    BaseScreen <|-- ConversionScreen
    BaseScreen <|-- PreviewScreen
    BaseScreen <|-- GalleryScreen
    BaseScreen <|-- SettingsScreen
    BaseScreen <|-- ProfileScreen
```

**Screen Hierarchy:**
- **BaseScreen**: Abstract base class for all screens
- **SplashScreen**: Application loading screen
- **HomeScreen**: Main dashboard with conversion options
- **ConversionScreen**: Conversion type selection and configuration
- **PreviewScreen**: Result preview with save/share options
- **GalleryScreen**: User's created artwork gallery
- **SettingsScreen**: Application preferences and configuration
- **ProfileScreen**: User statistics and account information

### 4. Event Handling Architecture

```mermaid
classDiagram
    class EventBus {
        +subscribers: Dict[str, List[Callable]]
        +subscribe(event_type: str, callback: Callable) None
        +unsubscribe(event_type: str, callback: Callable) None
        +publish(event: Event) None
        +clear() None
    }

    class Event {
        +type: str
        +data: Dict
        +timestamp: datetime
        +source: str
    }

    class EventTypes {
        <<enumeration>>
        +SCREEN_CHANGED
        +IMAGE_LOADED
        +CONVERSION_STARTED
        +CONVERSION_COMPLETED
        +CONVERSION_ERROR
        +THEME_CHANGED
        +SETTINGS_UPDATED
        +NAVIGATION_REQUEST
    }

    EventBus *-- Event
```

**Event Flow:**
```mermaid
graph LR
    A[User Action] --> B[Widget Event]
    B --> C[Screen Handler]
    C --> D[EventBus.publish]
    D --> E[AppController]
    E --> F[State Update]
    F --> G[UI Update]
```

## 🔄 Conversion System Architecture

### Abstract Base Converter Pattern

```mermaid
classDiagram
    class BaseConverter {
        <<abstract>>
        +name: str
        +description: str
        +supported_formats: List[str]
        +parameters: Dict[str, Any]
        +convert(image: Image, **kwargs) Image
        +get_preview(image: Image, **kwargs) Image
        +validate_parameters(params: Dict) bool
        +get_default_parameters() Dict
        +estimate_processing_time(image_size: Tuple) float
    }

    class ConverterFactory {
        +converters: Dict[str, Type[BaseConverter]]
        +register_converter(name: str, converter_class: Type) None
        +create_converter(name: str) BaseConverter
        +get_available_converters() List[str]
        +get_converter_info(name: str) Dict
    }

    class ImageProcessor {
        +pipeline: List[ProcessingStep]
        +cache_manager: CacheManager
        +process_image(image: Image, steps: List) Image
        +add_step(step: ProcessingStep) None
        +remove_step(step_id: str) None
    }

    BaseConverter <|-- PencilSketchConverter
    BaseConverter <|-- ColoredSketchConverter
    BaseConverter <|-- TurtleGraphicsConverter
    BaseConverter <|-- TurtleColorGraphicsConverter

    ConverterFactory *-- BaseConverter
    ImageProcessor *-- ProcessingStep
```

**Converter Interface:**
```python
class BaseConverter(ABC):
    """Abstract base class for all image converters."""

    @abstractmethod
    def convert(self, image: Image, **kwargs) -> Image:
        """Convert the input image to the target format."""

    @abstractmethod
    def get_preview(self, image: Image, **kwargs) -> Image:
        """Generate a preview of the conversion."""

    def validate_parameters(self, params: Dict[str, Any]) -> bool:
        """Validate conversion parameters."""
        return True

    def get_default_parameters(self) -> Dict[str, Any]:
        """Get default conversion parameters."""
        return {}

    def estimate_processing_time(self, image_size: Tuple[int, int]) -> float:
        """Estimate processing time in seconds."""
        return 1.0
```

### Specific Converter Implementations

#### Pencil Sketch Converter
```python
class PencilSketchConverter(BaseConverter):
    def __init__(self):
        self.name = "pencil_sketch"
        self.description = "Convert image to pencil sketch using OpenCV"
        self.supported_formats = ["PNG", "JPEG", "JPG", "BMP"]

    def convert(self, image: Image, intensity: float = 0.5, **kwargs) -> Image:
        """Convert image to pencil sketch."""
        # OpenCV implementation
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        inverted = cv2.bitwise_not(gray)
        blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
        inverted_blurred = cv2.bitwise_not(blurred)
        sketch = cv2.divide(gray, inverted_blurred, scale=256.0)
        return sketch

    def get_default_parameters(self) -> Dict[str, Any]:
        return {"intensity": 0.5, "blur_kernel": 21}
```

#### Colored Sketch Converter
```python
class ColoredSketchConverter(BaseConverter):
    def __init__(self):
        self.name = "colored_sketch"
        self.description = "Create colored sketch effect"

    def convert(self, image: Image, **kwargs) -> Image:
        """Convert image to colored sketch."""
        # Bilateral filtering for color preservation
        filtered = cv2.bilateralFilter(image, 9, 75, 75)
        # Convert to grayscale for edges
        gray = cv2.cvtColor(filtered, cv2.COLOR_BGR2GRAY)
        # Edge detection
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                    cv2.THRESH_BINARY, 9, 2)
        # Combine color and edges
        return cv2.bitwise_and(filtered, filtered, mask=edges)
```

#### Turtle Graphics Converter
```python
class TurtleGraphicsConverter(BaseConverter):
    def __init__(self):
        self.name = "turtle_graphics"
        self.description = "Convert image to turtle graphics"

    def convert(self, image: Image, **kwargs) -> str:
        """Generate turtle graphics code from image."""
        # Convert to grayscale and resize
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        resized = cv2.resize(gray, (100, 100))

        # Generate turtle code
        turtle_code = self._image_to_turtle_code(resized)
        return turtle_code

    def _image_to_turtle_code(self, image: np.ndarray) -> str:
        """Convert pixel data to turtle graphics commands."""
        # Implementation using sketchpy or manual turtle commands
        pass
```

## 🎨 UI Architecture

### Screen Class Hierarchy

```mermaid
classDiagram
    class BaseScreen {
        <<abstract>>
        +name: str
        +widgets: List[Widget]
        +layout: Layout
        +theme: Theme
        +on_show(data: Dict) None
        +on_hide() None
        +on_resize(width: int, height: int) None
        +handle_event(event: Event) bool
        +render() None
        +update() None
        +add_widget(widget: Widget) None
        +remove_widget(widget_id: str) None
    }

    class Widget {
        +id: str
        +position: Tuple[int, int]
        +size: Tuple[int, int]
        +visible: bool
        +enabled: bool
        +style: Dict
        +render() None
        +handle_event(event: Event) bool
        +update_style(theme: Theme) None
    }

    BaseScreen *-- Widget

    BaseScreen <|-- HomeScreen
    BaseScreen <|-- ConversionScreen
    BaseScreen <|-- PreviewScreen
    BaseScreen <|-- GalleryScreen
    BaseScreen <|-- SettingsScreen

    Widget <|-- Button
    Widget <|-- ImageView
    Widget <|-- TextView
    Widget <|-- CardView
    Widget <|-- ProgressBar
    Widget <|-- Slider
```

### Navigation Components

#### Bottom Navigation Bar
```python
class BottomNavigationBar:
    def __init__(self, items: List[NavItem]):
        self.items = items
        self.active_item = "home"
        self.on_item_selected: Optional[Callable] = None

    def set_active(self, item_id: str) -> None:
        """Set the active navigation item."""

    def render(self) -> None:
        """Render the navigation bar."""

    def handle_click(self, position: Tuple[int, int]) -> bool:
        """Handle click events on navigation items."""
```

#### Drawer Menu
```python
class DrawerMenu:
    def __init__(self, items: List[DrawerItem]):
        self.items = items
        self.is_open = False
        self.animation_duration = 0.3

    def toggle(self) -> None:
        """Toggle drawer open/close state."""

    def add_item(self, item: DrawerItem) -> None:
        """Add a new drawer item."""

    def render(self) -> None:
        """Render the drawer menu."""
```

### Theme Management System

```mermaid
classDiagram
    class ThemeManager {
        +current_theme: Theme
        +themes: Dict[str, Theme]
        +apply_theme(theme_name: str) None
        +get_theme(theme_name: str) Theme
        +register_theme(name: str, theme: Theme) None
        +get_current_colors() Dict[str, str]
    }

    class Theme {
        +name: str
        +colors: Dict[str, str]
        +fonts: Dict[str, str]
        +spacing: Dict[str, int]
        +border_radius: int
        +elevation_shadows: Dict[int, str]
    }

    class MaterialTheme {
        +primary_color: str
        +secondary_color: str
        +background_color: str
        +surface_color: str
        +error_color: str
        +on_primary: str
        +on_secondary: str
        +on_background: str
        +on_surface: str
        +on_error: str
    }

    Theme <|-- MaterialTheme
    ThemeManager *-- Theme
```

## 💾 Data Management Architecture

### Image Handling and Caching

```mermaid
classDiagram
    class ImageManager {
        +cache_manager: CacheManager
        +temp_directory: Path
        +output_directory: Path
        +load_image(file_path: str) Image
        +save_image(image: Image, file_path: str, format: str) bool
        +get_image_info(file_path: str) Dict
        +validate_image(file_path: str) bool
        +resize_image(image: Image, size: Tuple) Image
        +convert_format(image: Image, target_format: str) Image
    }

    class CacheManager {
        +cache_directory: Path
        +max_cache_size: int
        +cache_ttl: int
        +get_cached_item(key: str) Any
        +set_cached_item(key: str, value: Any, ttl: int) None
        +clear_cache() None
        +cleanup_expired() None
        +get_cache_size() int
    }

    class GalleryManager {
        +gallery_directory: Path
        +metadata_file: Path
        +artwork_items: List[ArtworkItem]
        +load_gallery() None
        +save_artwork(artwork: ArtworkItem) None
        +delete_artwork(artwork_id: str) bool
        +get_artwork(artwork_id: str) ArtworkItem
        +search_artworks(query: str) List[ArtworkItem]
    }

    ImageManager *-- CacheManager
    GalleryManager *-- ArtworkItem
```

### Settings Persistence

```python
class SettingsManager:
    def __init__(self, config_manager: ConfigManager):
        self.config_manager = config_manager
        self.settings_file = "config/settings.json"
        self.auto_save = True

    def get_setting(self, key: str, default: Any = None) -> Any:
        """Get a setting value."""

    def set_setting(self, key: str, value: Any) -> bool:
        """Set a setting value."""

    def save_settings(self) -> bool:
        """Save settings to file."""

    def load_settings(self) -> bool:
        """Load settings from file."""

    def reset_to_defaults(self) -> None:
        """Reset all settings to defaults."""
```

## 🛠️ Utility Modules

### File Operations Module

```python
class FileManager:
    @staticmethod
    def ensure_directory(path: str) -> bool:
        """Ensure directory exists."""

    @staticmethod
    def get_file_size(file_path: str) -> int:
        """Get file size in bytes."""

    @staticmethod
    def get_file_extension(file_path: str) -> str:
        """Get file extension."""

    @staticmethod
    def validate_file_path(file_path: str) -> bool:
        """Validate file path."""

    @staticmethod
    def copy_file(src: str, dst: str) -> bool:
        """Copy file from source to destination."""
```

### Image Validation Module

```python
class ImageValidator:
    @staticmethod
    def validate_image_format(file_path: str, allowed_formats: List[str]) -> bool:
        """Validate image format."""

    @staticmethod
    def validate_image_size(file_path: str, max_size_mb: int) -> bool:
        """Validate image size."""

    @staticmethod
    def validate_image_dimensions(file_path: str, max_width: int, max_height: int) -> bool:
        """Validate image dimensions."""

    @staticmethod
    def get_image_info(file_path: str) -> Dict[str, Any]:
        """Get comprehensive image information."""
```

### Progress Tracking Module

```python
class ProgressTracker:
    def __init__(self):
        self.current_task = ""
        self.total_steps = 0
        self.current_step = 0
        self.on_progress: Optional[Callable[[float], None]] = None

    def start_task(self, task_name: str, total_steps: int) -> None:
        """Start a new task."""

    def update_progress(self, step_increment: int = 1) -> None:
        """Update progress."""

    def complete_task(self) -> None:
        """Mark task as completed."""

    def get_progress_percentage(self) -> float:
        """Get current progress as percentage."""
```

### Error Handling Module

```python
class ErrorHandler:
    @staticmethod
    def handle_error(error: Exception, context: str = "") -> None:
        """Handle and log errors."""

    @staticmethod
    def create_error_message(error: Exception, user_message: str) -> str:
        """Create user-friendly error message."""

    @staticmethod
    def log_error(error: Exception, context: str) -> None:
        """Log error with context."""

    @staticmethod
    def is_recoverable_error(error: Exception) -> bool:
        """Check if error is recoverable."""
```

## 🔗 Component Interaction Diagrams

### Main Application Flow

```mermaid
graph TD
    A[AppController] --> B[ScreenManager]
    A --> C[NavigationManager]
    A --> D[EventBus]
    A --> E[ConfigManager]

    B --> F[BaseScreen]
    C --> G[BottomNavigationBar]
    C --> H[DrawerMenu]
    F --> I[Widget System]

    J[ImageManager] --> K[CacheManager]
    J --> L[GalleryManager]
    M[ConverterFactory] --> N[BaseConverter]
    N --> O[ImageProcessor]
```

### Conversion Process Flow

```mermaid
graph TD
    A[User selects conversion] --> B[ConversionScreen]
    B --> C[ConverterFactory.create_converter]
    C --> D[BaseConverter.convert]
    D --> E[ImageProcessor.process_image]
    E --> F[ProgressTracker]
    F --> G[PreviewScreen]
    G --> H[GalleryManager.save_artwork]
```

### Event-Driven Architecture

```mermaid
graph TD
    A[UI Event] --> B[EventBus.publish]
    B --> C[AppController]
    C --> D[State Update]
    D --> E[UI Update]
    E --> F[Screen Refresh]
```

## ✅ SOLID Principles Compliance

### Single Responsibility Principle (SRP)
- Each class has a single, well-defined responsibility
- `BaseConverter` handles only conversion logic
- `ImageManager` handles only image operations
- `ScreenManager` handles only screen lifecycle

### Open/Closed Principle (OCP)
- Architecture is open for extension through:
  - Plugin system for new converters
  - Theme system for new UI themes
  - Factory pattern for new screen types
- Closed for modification of core functionality

### Liskov Substitution Principle (LSP)
- All converter implementations can be used interchangeably
- All screen types implement the same `BaseScreen` interface
- All widgets implement the same `Widget` interface

### Interface Segregation Principle (ISP)
- Specific interfaces for different component types
- `BaseConverter` defines only conversion-related methods
- `BaseScreen` defines only screen-related methods
- No forced dependencies on unused methods

### Dependency Inversion Principle (DIP)
- High-level modules depend on abstractions
- `AppController` depends on interfaces, not concrete classes
- Dependency injection through constructor parameters
- Easy to mock dependencies for testing

## 🎨 Material Design Integration

### Design Tokens
```python
class MaterialDesignTokens:
    # Color system
    PRIMARY_COLOR = "#2196F3"
    SECONDARY_COLOR = "#FFC107"
    BACKGROUND_COLOR = "#FFFFFF"
    SURFACE_COLOR = "#F5F5F5"
    ERROR_COLOR = "#F44336"

    # Typography
    HEADLINE1_SIZE = 32
    HEADLINE2_SIZE = 24
    BODY1_SIZE = 16
    CAPTION_SIZE = 12

    # Spacing
    SPACING_1 = 4
    SPACING_2 = 8
    SPACING_3 = 16
    SPACING_4 = 24

    # Border radius
    BORDER_RADIUS = 8
    CARD_ELEVATION = 2
```

### Component Architecture
- **MaterialCard**: Elevated card component for conversion options
- **MaterialButton**: Ripple effect button with proper states
- **MaterialAppBar**: Top app bar with proper elevation
- **MaterialBottomNavigation**: Bottom navigation with active indicators
- **MaterialDrawer**: Side drawer with proper animations

## 🚀 Implementation Roadmap

1. **Phase 1**: Core architecture implementation
   - Base classes and interfaces
   - Configuration management
   - Basic screen framework

2. **Phase 2**: Conversion system
   - Abstract converter pattern
   - OpenCV-based converters
   - Turtle graphics integration

3. **Phase 3**: UI framework
   - Material design components
   - Navigation system
   - Theme management

4. **Phase 4**: Data management
   - Image handling and caching
   - Gallery management
   - Settings persistence

5. **Phase 5**: Advanced features
   - Plugin system
   - Export capabilities
   - Performance optimization

This architecture provides a solid foundation for Artify Studio while maintaining flexibility for future enhancements and ensuring maintainability through clean, modular design.