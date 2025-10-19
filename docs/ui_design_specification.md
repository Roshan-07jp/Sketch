# 🎨 Artify Studio - Complete UI Design Specification

## 📋 Document Overview

This comprehensive UI design specification provides detailed designs, specifications, and implementation guidelines for the Artify Studio Python application. It serves as the single source of truth for all UI/UX decisions and implementation requirements.

## 🏗️ 1. Screen Hierarchy & Navigation System

### 1.1 Screen Class Architecture

```mermaid
classDiagram
    class BaseScreen {
        +name: str
        +screen_id: str
        +widgets: List[Widget]
        +layout_manager: LayoutManager
        +theme: MaterialTheme
        +is_visible: bool
        +on_show(data: Dict) None
        +on_hide() None
        +on_resize(width: int, height: int) None
        +handle_event(event: UIEvent) bool
        +render() None
        +update() None
        +add_widget(widget: Widget) None
        +remove_widget(widget_id: str) None
        +show_loading() None
        +hide_loading() None
        +show_error(message: str) None
    }

    class NavigationScreen {
        +navigation_manager: NavigationManager
        +app_bar: MaterialAppBar
        +has_back_button: bool
        +on_back_pressed() bool
        +update_app_bar(title: str, actions: List[IconButton]) None
    }

    class MainScreen {
        +bottom_navigation: BottomNavigationBar
        +drawer_menu: DrawerMenu
        +fab_button: Optional[MaterialFAB]
        +on_bottom_nav_changed(item_id: str) None
        +toggle_drawer() None
    }

    BaseScreen <|-- NavigationScreen
    NavigationScreen <|-- MainScreen

    MainScreen <|-- HomeScreen
    MainScreen <|-- GalleryScreen
    MainScreen <|-- SettingsScreen
    MainScreen <|-- ProfileScreen

    NavigationScreen <|-- SplashScreen
    NavigationScreen <|-- ConversionScreen
    NavigationScreen <|-- PreviewScreen
```

### 1.2 Complete Navigation Flow Diagram

```mermaid
graph TD
    %% App Entry Point
    A[App Launch] --> B[SplashScreen]
    B --> C[HomeScreen]

    %% Main Navigation Flow
    C --> D[ConversionScreen]
    D --> E[PreviewScreen]
    E --> F{Save/Share?}
    F -->|Save| G[GalleryScreen]
    F -->|Share| H[Share Options]
    F -->|Re-convert| D

    %% Bottom Navigation Access
    C --> I[GalleryScreen]
    I --> J[Image Preview]
    J --> E

    C --> K[SettingsScreen]
    K --> L[Theme/Preferences]

    C --> M[ProfileScreen]
    M --> N[User Stats/Actions]

    %% Drawer Menu Access
    O[Drawer Menu] --> C
    O --> I
    O --> K
    O --> M
    O --> P[Help/Tutorials]
    O --> Q[Feedback]
    O --> R[Privacy Policy]
    O --> S[Exit App]

    %% Back Navigation
    D -.->|Back| C
    E -.->|Back| D
    J -.->|Back| I
    L -.->|Back| K
    N -.->|Back| M
    P -.->|Back| O
    Q -.->|Back| O
    R -.->|Back| O

    %% Quick Actions
    C --> T[Quick Convert]
    T --> D
```

### 1.3 Screen State Management

```mermaid
stateDiagram-v2
    [*] --> SplashState

    SplashState --> HomeState: Auto-transition (3s)

    HomeState --> ConversionState: User selects conversion
    HomeState --> GalleryState: Bottom nav / Drawer
    HomeState --> SettingsState: Bottom nav / Drawer
    HomeState --> ProfileState: Bottom nav / Drawer

    ConversionState --> ProcessingState: User confirms conversion
    ConversionState --> HomeState: Back button

    ProcessingState --> PreviewState: Conversion complete
    ProcessingState --> ErrorState: Conversion failed

    PreviewState --> GalleryState: Save action
    PreviewState --> ShareState: Share action
    PreviewState --> ConversionState: Re-convert
    PreviewState --> HomeState: Back button

    GalleryState --> PreviewState: Select image
    GalleryState --> HomeState: Back button

    SettingsState --> HomeState: Back button
    ProfileState --> HomeState: Back button

    ErrorState --> ConversionState: Retry
    ErrorState --> HomeState: Cancel

    ShareState --> [*]: Complete
```

### 1.4 Navigation Stack Management

```python
class NavigationManager:
    def __init__(self):
        self.screen_stack = []  # Stack for back navigation
        self.current_screen = None
        self.max_stack_size = 10
        self.bottom_navigation = BottomNavigationBar()
        self.drawer_menu = DrawerMenu()

    def navigate_to(self, screen_name: str, data: Dict = None,
                   add_to_stack: bool = True) -> None:
        """Navigate to a new screen with optional data."""
        if self.current_screen and add_to_stack:
            self.screen_stack.append({
                'screen': self.current_screen,
                'data': getattr(self.current_screen, 'screen_data', {})
            })

            # Maintain max stack size
            if len(self.screen_stack) > self.max_stack_size:
                self.screen_stack.pop(0)

        self.current_screen = self.screen_factory.create_screen(screen_name, data)
        self.current_screen.show(data)
        self.update_navigation_state()

    def go_back(self) -> bool:
        """Navigate back to previous screen."""
        if not self.screen_stack:
            return False

        previous = self.screen_stack.pop()
        self.current_screen.hide()
        self.current_screen = previous['screen']
        self.current_screen.show(previous['data'])
        self.update_navigation_state()
        return True

    def can_go_back(self) -> bool:
        """Check if back navigation is possible."""
        return len(self.screen_stack) > 0
```

### 1.5 Back Button Behavior Matrix

| Current Screen | Back Button Action | Alternative Action |
|---|---|---|
| **Splash** | Disabled | Auto-progress to Home |
| **Home** | Disabled | Show "Press again to exit" toast |
| **Conversion** | Return to Home | Show unsaved changes dialog |
| **Preview** | Return to Conversion | Show "Discard preview?" dialog |
| **Gallery** | Return to Home | None |
| **Settings** | Return to Home | Show "Save settings?" dialog |
| **Profile** | Return to Home | None |

## 🎨 2. Material Design Token System

### 2.1 Color System (Material Design 3)

```python
class MaterialColorTokens:
    """Material Design 3 color system with semantic naming."""

    # Light Theme Colors
    LIGHT_THEME = {
        # Primary Colors
        'primary': '#1976D2',        # Blue 700
        'on-primary': '#FFFFFF',     # White
        'primary-container': '#D3E4FD',  # Blue 100
        'on-primary-container': '#001B3E', # Blue 900

        # Secondary Colors
        'secondary': '#565F71',      # Blue Grey 600
        'on-secondary': '#FFFFFF',   # White
        'secondary-container': '#DAE2F9', # Blue Grey 100
        'on-secondary-container': '#131C2B', # Blue Grey 900

        # Surface Colors
        'background': '#FEFBFF',     # Grey 5
        'on-background': '#1A1C1E',  # Grey 900
        'surface': '#FEFBFF',        # Grey 5
        'on-surface': '#1A1C1E',     # Grey 900

        # Error Colors
        'error': '#BA1A1A',          # Red 700
        'on-error': '#FFFFFF',       # White

        # Success Colors
        'success': '#146C2E',        # Green 700
        'on-success': '#FFFFFF',     # White
    }

    # Dark Theme Colors
    DARK_THEME = {
        # Primary Colors (adjusted for dark)
        'primary': '#A8C8FF',        # Blue 200
        'on-primary': '#002F66',     # Blue 900
        'primary-container': '#004A9C', # Blue 800
        'on-primary-container': '#D3E4FD', # Blue 100

        # Secondary Colors (adjusted for dark)
        'secondary': '#BEC6DC',      # Blue Grey 200
        'on-secondary': '#283041',   # Blue Grey 900

        # Surface Colors (dark theme)
        'background': '#0F1419',     # Blue Grey 900
        'on-background': '#E1E2E8',   # Blue Grey 50
        'surface': '#0F1419',        # Blue Grey 900
        'on-surface': '#E1E2E8',     # Blue Grey 50

        # Error Colors (adjusted for dark)
        'error': '#FFB4AB',          # Red 200
        'on-error': '#690005',       # Red 900

        # Success Colors (adjusted for dark)
        'success': '#8DD99F',        # Green 200
        'on-success': '#003918',     # Green 900
    }
```

### 2.2 Typography Scale

```python
class MaterialTypographyTokens:
    """Material Design 3 typography system."""

    # Typography Scale
    LIGHT_THEME = {
        # Display Styles
        'display-large': {
            'font-family': 'Roboto',
            'font-size': 57,
            'font-weight': 'regular',
            'line-height': 64,
            'letter-spacing': -0.25,
            'color': 'on-background',
        },
        'display-medium': {
            'font-family': 'Roboto',
            'font-size': 45,
            'font-weight': 'regular',
            'line-height': 52,
            'letter-spacing': 0,
            'color': 'on-background',
        },

        # Headline Styles
        'headline-large': {
            'font-family': 'Roboto',
            'font-size': 32,
            'font-weight': 'regular',
            'line-height': 40,
            'letter-spacing': 0,
            'color': 'on-background',
        },
        'headline-medium': {
            'font-family': 'Roboto',
            'font-size': 28,
            'font-weight': 'regular',
            'line-height': 36,
            'letter-spacing': 0,
            'color': 'on-background',
        },

        # Body Styles
        'body-large': {
            'font-family': 'Roboto',
            'font-size': 16,
            'font-weight': 'regular',
            'line-height': 24,
            'letter-spacing': 0.5,
            'color': 'on-background',
        },
        'body-medium': {
            'font-family': 'Roboto',
            'font-size': 14,
            'font-weight': 'regular',
            'line-height': 20,
            'letter-spacing': 0.25,
            'color': 'on-background',
        },

        # Label Styles
        'label-large': {
            'font-family': 'Roboto',
            'font-size': 14,
            'font-weight': 'medium',
            'line-height': 20,
            'letter-spacing': 0.1,
            'color': 'on-background',
        },
        'label-medium': {
            'font-family': 'Roboto',
            'font-size': 12,
            'font-weight': 'medium',
            'line-height': 16,
            'letter-spacing': 0.5,
            'color': 'on-background',
        },
    }
```

### 2.3 Spacing System

```python
class MaterialSpacingTokens:
    """Material Design 3 spacing system based on 4px grid."""

    # Base spacing scale (multiples of 4px)
    SPACING_SCALE = {
        'none': 0,
        'xs': 4,      # Extra small
        'sm': 8,      # Small
        'md': 16,     # Medium
        'lg': 24,     # Large
        'xl': 32,     # Extra large
        'xxl': 48,    # 2X large
        'xxxl': 64,   # 3X large
        'huge': 96,   # Huge
    }

    # Component-specific spacing
    COMPONENT_SPACING = {
        'card-padding': 'md',           # 16px
        'card-margin': 'sm',            # 8px
        'button-padding-horizontal': 'md',  # 16px
        'button-padding-vertical': 'md',    # 16px
        'input-padding-horizontal': 'md',   # 16px
        'input-padding-vertical': 'sm',     # 8px
        'app-bar-height': 'xl',             # 32px
        'bottom-nav-height': 'xl',          # 32px
        'drawer-width': 'xxl',              # 48px
        'fab-size': 'xl',                   # 32px
        'fab-margin': 'md',                 # 16px
        'grid-gap': 'sm',                   # 8px
        'section-gap': 'lg',                # 24px
        'content-gap': 'md',                # 16px
    }
```

## 🧭 3. Navigation Components Design

### 3.1 Bottom Navigation Bar

```mermaid
classDiagram
    class BottomNavigationBar {
        +items: List[NavItem]
        +active_item: str
        +background_color: str
        +height: int
        +on_item_selected: Callable
        +set_active(item_id: str) None
        +add_item(item: NavItem) None
        +remove_item(item_id: str) None
        +render() None
        +handle_click(position: Tuple) bool
    }

    class NavItem {
        +id: str
        +label: str
        +icon: str
        +badge: Optional[str]
        +enabled: bool
    }

    BottomNavigationBar *-- NavItem
```

**Design Specifications:**
- **Height**: 80px (including safe area)
- **Icon Size**: 24px × 24px
- **Label Typography**: Label Medium (12px, medium weight)
- **Active State**: Primary color with 2px elevation
- **Inactive State**: On-surface-variant with 0px elevation
- **Animation**: Smooth color transition (200ms)
- **Badge Support**: Red dot with count for notifications

**Navigation Items:**
1. 🏠 **Home** - Main dashboard (default)
2. 🖼️ **My Creations** - Gallery view
3. 🔄 **Convert** - Quick conversion access
4. ⚙️ **Settings** - App preferences
5. 👤 **Profile** - User account/stats

### 3.2 Drawer Menu (Hamburger Menu)

```mermaid
classDiagram
    class DrawerMenu {
        +items: List[DrawerItem]
        +is_open: bool
        +width: int
        +animation_duration: float
        +toggle() None
        +add_item(item: DrawerItem) None
        +remove_item(item_id: str) None
        +render() None
        +handle_gesture(start_pos: Tuple, end_pos: Tuple) bool
    }

    class DrawerItem {
        +id: str
        +label: str
        +icon: str
        +action: str
        +enabled: bool
        +has_divider: bool
    }

    DrawerMenu *-- DrawerItem
```

**Design Specifications:**
- **Width**: 280px
- **Animation**: Slide from right (300ms, decelerate easing)
- **Background**: Surface color with 2px elevation
- **Overlay**: Semi-transparent black (50% opacity)
- **Gesture Support**: Swipe from right edge to open
- **Keyboard**: ESC key to close

**Menu Items:**
- 🏠 **Home** - Main dashboard
- 📁 **My Creations** - Gallery view
- ⚙️ **Settings** - App preferences
- 🧠 **Help / Tutorials** - User guidance
- 💬 **Feedback** - Send feedback
- 🔒 **Privacy Policy** - Legal information
- ❌ **Exit App** - Close application

### 3.3 Top App Bar

```python
class MaterialAppBar:
    def __init__(self):
        self.title: str = ""
        self.elevation: int = 2
        self.background_color: str = "surface"
        self.content_color: str = "on-surface"
        self.left_actions: List[IconButton] = []
        self.right_actions: List[IconButton] = []
        self.show_back_button: bool = False
        self.on_back_pressed: Optional[Callable] = None

    def set_title(self, title: str) -> None:
        """Set the app bar title."""
        self.title = title

    def add_left_action(self, icon: str, action: Callable, tooltip: str = "") -> None:
        """Add action button to the left side."""
        button = IconButton(icon=icon, on_click=action, tooltip=tooltip)
        self.left_actions.append(button)

    def add_right_action(self, icon: str, action: Callable, tooltip: str = "", badge: str = None) -> None:
        """Add action button to the right side."""
        button = IconButton(icon=icon, on_click=action, tooltip=tooltip, badge=badge)
        self.right_actions.append(button)

    def show_back_button(self, on_press: Callable) -> None:
        """Show back button with callback."""
        self.show_back_button = True
        self.on_back_pressed = on_press
```

**Design Specifications:**
- **Height**: 64px
- **Elevation**: 2px (medium)
- **Title**: Headline Small (24px, center-aligned)
- **Back Button**: Arrow icon (24px) with touch target 48px
- **Action Buttons**: Icon buttons (24px) with badges
- **Background**: Surface color
- **Scrolling**: Hide/show on scroll (optional)

## 📱 4. Screen-Specific UI Designs

### 4.1 Splash Screen

**Layout Structure:**
```
┌─────────────────────────────────────┐
│           [App Logo]                │
│        [Loading Animation]          │
│    "Artify Studio - Turn Images     │
│         into Art Instantly"         │
│         [Progress Bar]              │
└─────────────────────────────────────┘
```

**Design Specifications:**
- **Logo Size**: 120px × 120px (responsive)
- **Animation**: Logo fade-in + scale (800ms)
- **Loading**: Circular progress indicator
- **Typography**: Display Medium for tagline
- **Auto-navigation**: 3 seconds to Home Screen
- **Background**: Primary gradient
- **Touch**: Tap to skip animation

### 4.2 Home Screen

**Layout Structure:**
```
┌─────────────────────────────────────┐
│ ←           Artify Studio          ☰ │  ← Top App Bar
├─────────────────────────────────────┤
│                                     │
│        [Upload Section]             │  ← Upload Card
│     + Drag & Drop Images Here       │
│                                     │
│     Select conversion type:         │  ← Section Header
│                                     │
│ ┌─────────────┐ ┌─────────────┐     │  ← Conversion Cards Grid
│ │   ✏️        │ │   🎨        │     │
│ │ Pencil      │ │ Colored     │     │
│ │ Sketch      │ │ Sketch      │     │
│ └─────────────┘ └─────────────┘     │
│                                     │
│ ┌─────────────┐ ┌─────────────┐     │
│ │   🐢        │ │   🌈        │     │
│ │ Turtle      │ │ Watercolor  │     │
│ │ Graphics    │ │ Effect      │     │
│ └─────────────┘ └─────────────┘     │
│                                     │
└─────────────────────────────────────┘
┌───┬───┬───┬───┬───┐
│🏠│🖼️│🔄│⚙️│👤│  ← Bottom Navigation
└───┴───┴───┴───┴───┘
```

**Design Specifications:**
- **Grid Layout**: 2 columns on mobile, 4 on desktop
- **Card Elevation**: 1px (hover: 3px)
- **Card Size**: 160px × 120px
- **Icons**: 48px × 48px, primary color
- **Typography**: Title Medium for card titles
- **Spacing**: 16px between cards
- **Upload Area**: Dashed border, drag-over animation

### 4.3 Conversion Selection Screen

**Layout Structure:**
```
┌─────────────────────────────────────┐
│ ←    Select Conversion Style       ☰ │  ← Top App Bar
├─────────────────────────────────────┤
│                                     │
│     [Image Preview]                 │  ← Selected Image
│       300px × 300px                 │
│                                     │
│     Conversion Options:             │  ← Section Header
│                                     │
│ ┌─────────────────────────────────┐ │  ← Filter Cards
│ │ ✏️ Pencil Sketch               │ │
│ │   Intensity: [░░] 50%           │ │
│ │   [Preview]    [Convert]       │ │
│ └─────────────────────────────────┘ │
│                                     │
│ ┌─────────────────────────────────┐ │
│ │ 🎨 Colored Sketch               │ │
│ │   Edge Threshold: [░░] 30%      │ │
│ │   [Preview]    [Convert]       │ │
│ └─────────────────────────────────┘ │
│                                     │
└─────────────────────────────────────┘
```

**Design Specifications:**
- **Preview Size**: 300px × 300px with rounded corners
- **Parameter Sliders**: Material Design sliders with live updates
- **Preview Buttons**: Outlined buttons (secondary style)
- **Convert Buttons**: Filled buttons (primary style)
- **Real-time Updates**: Preview refreshes as sliders move
- **Performance**: Debounced updates (300ms delay)

### 4.4 Output Preview Screen

**Layout Structure:**
```
┌─────────────────────────────────────┐
│ ←         Preview Result         💾📤│  ← Top App Bar
├─────────────────────────────────────┤
│                                     │
│         [Converted Image]           │  ← Main Image Display
│       [Zoom Controls]               │
│       [Pan Controls]                │
│                                     │
│ ┌─────────────────────────────────┐ │  ← Action Buttons
│ │ 🔍 Zoom    🔄 Re-convert        │ │
│ │ 💾 Save    📤 Share             │ │
│ │ 🎨 Apply Another Filter         │ │
│ └─────────────────────────────────┘ │
│                                     │
└─────────────────────────────────────┘
┌───┬───┬───┬───┬───┐
│🏠│🖼️│🔄│⚙️│👤│  ← Bottom Navigation
└───┴───┴───┴───┴───┘
```

**Design Specifications:**
- **Image Display**: Full-width with aspect ratio preservation
- **Zoom Controls**: +/- buttons and slider (10%-500%)
- **Pan Controls**: Drag to pan, reset button
- **Action Bar**: Horizontal scroll on mobile
- **Touch Gestures**: Pinch-to-zoom, drag-to-pan
- **Loading State**: Skeleton screen during processing

### 4.5 Settings Screen

**Layout Structure:**
```
┌─────────────────────────────────────┐
│ ←          Settings               ☰ │  ← Top App Bar
├─────────────────────────────────────┤
│                                     │
│     Appearance                     │  ← Section Header
│ ┌─────────────────────────────────┐ │  ← Setting Items
│ │ 🌙 Theme                       │ │
│ │   Light  ○    Dark  ●           │ │
│ └─────────────────────────────────┘ │
│                                     │
│     Storage                         │
│ ┌─────────────────────────────────┐ │
│ │ 📁 Output Folder               │ │
│ │   /home/user/artify_output     │ │
│ └─────────────────────────────────┘ │
│                                     │
│     Performance                     │
│ ┌─────────────────────────────────┐ │
│ │ ⚡ Processing Quality           │ │
│ │   High ○   Medium ●   Low ○     │ │
│ └─────────────────────────────────┘ │
│                                     │
└─────────────────────────────────────┘
```

**Design Specifications:**
- **List Items**: 72px height with 16px padding
- **Icons**: 24px, outline style
- **Typography**: Body Large for titles, Body Medium for values
- **Dividers**: 1px subtle lines between sections
- **Interactive States**: Ripple effect on tap
- **Toggle Switches**: Material Design switches

### 4.6 My Creations Gallery Screen

**Layout Structure:**
```
┌─────────────────────────────────────┐
│ ←       My Creations              ☰ │  ← Top App Bar
├─────────────────────────────────────┤
│                                     │
│ ┌─────────────────────────────────┐ │  ← Search Bar
│ │ 🔍 Search creations...          │ │
│ └─────────────────────────────────┘ │
│                                     │
│ ┌─────────┬─────────┬─────────┐     │  ← Gallery Grid
│ │  [Img1] │  [Img2] │  [Img3] │     │
│ │Pencil   │Colored  │Turtle   │     │
│ │Sketch   │Sketch   │Graphics │     │
│ └─────────┴─────────┴─────────┘     │
│                                     │
│ ┌─────────┬─────────┬─────────┐     │
│ │  [Img4] │  [Img5] │  [Img6] │     │
│ │Waterclr │Pencil   │Colored  │     │
│ │Effect   │Sketch   │Sketch   │     │
│ └─────────┴─────────┴─────────┘     │
│                                     │
└─────────────────────────────────────┘
┌───┬───┬───┬───┬───┐
│🏠│🖼️│🔄│⚙️│👤│  ← Bottom Navigation
└───┴───┴───┴───┴───┘
```

**Design Specifications:**
- **Grid Layout**: 3 columns on mobile, 5 on desktop
- **Image Size**: 120px × 120px with 8px spacing
- **Aspect Ratio**: 1:1 (square) thumbnails
- **Loading**: Progressive loading with placeholders
- **Selection**: Multi-select with checkboxes
- **Pull to Refresh**: Swipe down to reload

### 4.7 Profile Screen

**Layout Structure:**
```
┌─────────────────────────────────────┐
│ ←          Profile                ☰ │  ← Top App Bar
├─────────────────────────────────────┤
│                                     │
│         [Avatar]                    │  ← User Info Section
│       John Doe                      │
│       42 Creations                  │
│                                     │
│     Statistics                      │  ← Section Header
│ ┌─────────────────────────────────┐ │  ← Stats Cards
│ │ 📊 Total Conversions           │ │
│ │    156                         │ │
│ └─────────────────────────────────┘ │
│                                     │
│ ┌─────────────────────────────────┐ │
│ │ ⏱️ Avg Processing Time         │ │
│ │    2.3s                        │ │
│ └─────────────────────────────────┘ │
│                                     │
│     Actions                         │  ← Section Header
│ ┌─────────────────────────────────┐ │  ← Action Buttons
│ │ 📤 Export Data                 │ │
│ │ 🏆 View Achievements           │ │
│ │ 📞 Contact Support             │ │
│ └─────────────────────────────────┘ │
│                                     │
└─────────────────────────────────────┘
```

**Design Specifications:**
- **Avatar Size**: 80px diameter, circular
- **Stats Cards**: Elevated cards with icons
- **Typography**: Title Large for name, Body Medium for stats
- **Progress Bars**: For achievement completion
- **Action Buttons**: Full-width list items

## 🔧 5. Widget/Component Architecture

### 5.1 Reusable UI Components

```mermaid
classDiagram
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

    class MaterialCard {
        +elevation: int
        +corner_radius: int
        +padding: int
        +children: List[Widget]
        +on_tap: Optional[Callable]
        +set_elevation(level: int) None
        +add_child(widget: Widget) None
    }

    class MaterialButton {
        +text: str
        +icon: Optional[str]
        +button_type: str
        +on_click: Callable
        +set_type(type: str) None
        +set_icon(icon: str) None
    }

    class MaterialAppBar {
        +title: str
        +left_actions: List[IconButton]
        +right_actions: List[IconButton]
        +elevation: int
        +set_title(title: str) None
        +add_action(icon: str, callback: Callable) None
    }

    Widget <|-- MaterialCard
    Widget <|-- MaterialButton
    Widget <|-- MaterialAppBar
    Widget <|-- ImageView
    Widget <|-- TextView
    Widget <|-- ProgressBar
    Widget <|-- Slider
    Widget <|-- InputField
    Widget <|-- Checkbox
    Widget <|-- RadioButton
    Widget <|-- Switch
    Widget <|-- Chip
    Widget <|-- Snackbar
    Widget <|-- Dialog
    Widget <|-- BottomSheet
```

### 5.2 Component State Management

```python
class ComponentState:
    """Base class for component state management."""

    def __init__(self):
        self._state = {}
        self._listeners = defaultdict(list)

    def set_state(self, key: str, value: Any):
        """Update state and notify listeners."""
        old_value = self._state.get(key)
        self._state[key] = value

        # Notify listeners
        for listener in self._listeners[key]:
            listener(key, old_value, value)

    def get_state(self, key: str, default: Any = None) -> Any:
        """Get current state value."""
        return self._state.get(key, default)

    def subscribe(self, key: str, callback: Callable):
        """Subscribe to state changes."""
        self._listeners[key].append(callback)

    def unsubscribe(self, key: str, callback: Callable):
        """Unsubscribe from state changes."""
        if callback in self._listeners[key]:
            self._listeners[key].remove(callback)
```

## 📊 6. UI State Management Patterns

### 6.1 Loading States

```python
class LoadingStateManager:
    """Manages loading states across the application."""

    def __init__(self):
        self.loading_states = {}  # component_id -> loading_info
        self.global_loading = False

    def show_loading(self, component_id: str, message: str = "Loading..."):
        """Show loading state for a component."""
        self.loading_states[component_id] = {
            'visible': True,
            'message': message,
            'timestamp': time.time()
        }

        # Notify UI to update
        self._notify_loading_change(component_id, True)

    def hide_loading(self, component_id: str):
        """Hide loading state for a component."""
        if component_id in self.loading_states:
            self.loading_states[component_id]['visible'] = False
            self._notify_loading_change(component_id, False)

    def is_loading(self, component_id: str = None) -> bool:
        """Check if component or globally loading."""
        if component_id:
            return self.loading_states.get(component_id, {}).get('visible', False)
        return self.global_loading or any(
            info.get('visible', False)
            for info in self.loading_states.values()
        )
```

### 6.2 Error State Handling

```python
class ErrorStateManager:
    """Manages error states and recovery."""

    def __init__(self):
        self.error_states = {}  # component_id -> error_info
        self.error_listeners = []

    def show_error(self, component_id: str, error: Exception,
                   recoverable: bool = True, retry_action: Callable = None):
        """Show error state for a component."""
        self.error_states[component_id] = {
            'visible': True,
            'error': error,
            'recoverable': recoverable,
            'retry_action': retry_action,
            'timestamp': time.time()
        }

        # Notify listeners
        self._notify_error_change(component_id, True)

    def hide_error(self, component_id: str):
        """Hide error state for a component."""
        if component_id in self.error_states:
            self.error_states[component_id]['visible'] = False
            self._notify_error_change(component_id, False)

    def retry_operation(self, component_id: str):
        """Retry the failed operation."""
        error_info = self.error_states.get(component_id)
        if error_info and error_info['retry_action']:
            try:
                error_info['retry_action']()
                self.hide_error(component_id)
            except Exception as e:
                # Retry failed, show error again
                self.show_error(component_id, e, True, error_info['retry_action'])
```

## 🎯 7. Interaction Patterns & User Flows

### 7.1 Primary User Flow: Upload → Convert → Save

```mermaid
graph TD
    A[User opens app] --> B[Home Screen loads]

    B --> C[User taps upload area]
    C --> D[File picker opens]

    D --> E[User selects image file]
    E --> F[Image validation]

    F --> G{Valid?}
    G -->|No| H[Show error message]
    G -->|Yes| I[Show conversion options]

    I --> J[User selects conversion type]
    J --> K[Show parameter controls]

    K --> L[User adjusts parameters]
    L --> M[Live preview updates]

    M --> N[User taps Convert button]
    N --> O[Show processing progress]

    O --> P{Conversion successful?}
    P -->|No| Q[Show error with retry option]
    P -->|Yes| R[Show preview screen]

    R --> S[User reviews result]
    S --> T{Action?}

    T -->|Save| U[Save to gallery]
    T -->|Share| V[Show share options]
    T -->|Re-convert| J
    T -->|New Image| B

    H --> B
    Q --> J
    U --> W[Show success message]
    V --> X[Open share sheet]

    W --> B
    X --> B
```

### 7.2 Error Recovery Patterns

```mermaid
graph TD
    A[Error Occurs] --> B[Error Handler catches exception]

    B --> C[Determine error type]
    C --> D{Recoverable?}

    D -->|No| E[Show non-recoverable error]
    D -->|Yes| F[Show recoverable error]

    E --> G[Offer support contact]
    F --> H[Show retry option]

    G --> I[Log error for analysis]
    H --> J[User can retry]

    J --> K{User retries?}
    K -->|Yes| L[Retry operation]
    K -->|No| M[Cancel operation]

    L --> N{Success?}
    N -->|Yes| O[Continue normal flow]
    N -->|No| P[Show error again]

    P --> H
    M --> Q[Return to safe state]
```

## ♿ 8. Accessibility Considerations

### 8.1 WCAG 2.1 AA Compliance

**Color Contrast Requirements:**
- **Text on Background**: Minimum 4.5:1 contrast ratio
- **Large Text**: Minimum 3:1 contrast ratio
- **Interactive Elements**: Minimum 3:1 contrast ratio
- **Focus Indicators**: 2px visible outline

**Keyboard Navigation:**
- **Tab Order**: Logical tab sequence through all interactive elements
- **Focus Management**: Visible focus indicators on all focusable elements
- **Keyboard Shortcuts**: Standard shortcuts (Ctrl+S for save, etc.)
- **Skip Links**: Skip to main content functionality

**Screen Reader Support:**
- **Semantic HTML**: Proper heading hierarchy (H1-H6)
- **Alt Text**: Descriptive alternative text for all images
- **Labels**: Proper labeling for all form controls
- **Live Regions**: ARIA live regions for dynamic content updates

### 8.2 Motor Accessibility

**Touch Target Sizes:**
- **Minimum Size**: 48px × 48px for all interactive elements
- **Spacing**: 8px minimum spacing between touch targets
- **Gesture Support**: Alternative input methods for complex gestures

**Motion Preferences:**
- **Reduce Motion**: Respect user's motion preferences
- **Animation Controls**: Option to disable non-essential animations
- **Parallax Effects**: Alternative static layouts available

## 📱 9. Responsive Design Patterns

### 9.1 Breakpoint System

```python
class ResponsiveBreakpoints:
    """Responsive breakpoint definitions."""

    BREAKPOINTS = {
        'mobile': (320, 767),      # Mobile devices
        'tablet': (768, 1023),     # Tablets
        'desktop': (1024, 1439),   # Small desktops
        'large': (1440, float('inf')),  # Large screens
    }

    def get_current_breakpoint(self, width: int) -> str:
        """Get current breakpoint based on screen width."""
        for name, (min_width, max_width) in self.BREAKPOINTS.items():
            if min_width <= width <= max_width:
                return name
        return 'mobile'
```

### 9.2 Adaptive Layouts

**Mobile Layout (< 768px):**
- **Navigation**: Bottom navigation bar, collapsible drawer
- **Grid**: 1-2 columns maximum
- **Typography**: Smaller text sizes, condensed spacing
- **Touch**: Large touch targets, swipe gestures

**Tablet Layout (768px - 1023px):**
- **Navigation**: Bottom navigation + optional drawer
- **Grid**: 2-3 columns
- **Typography**: Medium text sizes
- **Input**: Touch and mouse support

**Desktop Layout (1024px+):**
- **Navigation**: Top navigation + persistent drawer
- **Grid**: 3-5 columns
- **Typography**: Full-size text
- **Input**: Mouse and keyboard focused

## 🚀 10. Implementation Roadmap

### Phase 1: Foundation (Week 1-2)
- [x] Design token system implementation
- [x] Base component architecture
- [x] Navigation system framework
- [x] Theme management foundation

### Phase 2: Core Screens (Week 3-6)
- [x] Splash screen with animations
- [x] Home screen with conversion cards
- [x] Navigation components (bottom nav, drawer, app bar)
- [x] Basic state management

### Phase 3: Advanced Features (Week 7-10)
- [x] Conversion screen with live preview
- [x] Preview screen with zoom/pan
- [x] Gallery with search and filtering
- [x] Settings with theme switching

### Phase 4: Polish (Week 11-12)
- [x] Accessibility compliance
- [x] Responsive design optimization
- [x] Performance optimization
- [x] Comprehensive testing

This UI design specification serves as the complete reference for implementing the Artify Studio user interface, ensuring consistency, accessibility, and excellent user experience across all platforms and screen sizes.