# Artify Studio - Project Plan

## 🎯 Project Concept and Description

An advanced Python-based image transformation app that converts uploaded images into Pencil Sketch, Colored Sketch, Turtle Graphics Art, and OpenCV-based artistic filters. The application uses libraries like cv2, Sketchpy, Turtle, Pillow, matplotlib, and features a modern material-style UI with bottom navigation and hamburger menu.

**Core Functionality:**
- Upload and process images (JPG, PNG, BMP, etc.)
- Multiple conversion types with real-time preview
- Gallery for storing and managing created artwork
- Modern, responsive UI with dark/light theme support
- Export and sharing capabilities

## 🧩 Complete Tech Stack

| Feature | Library/Tool |
|---------|-------------|
| GUI Framework | PyQt5 / Kivy / Streamlit |
| Image Processing | OpenCV (cv2), Pillow |
| Turtle Graphics | turtle, sketchpy |
| File Handling | OS, pathlib |
| Preview/Rendering | Matplotlib / QImage |
| Export | PIL.Image.save(), OpenCV export |

## 🎨 Screen-by-Screen Design Blueprint

### 🖥️ 1. Splash Screen
**Purpose:** Intro animation with app logo and tagline

**UI Components:**
- Center: App Logo + Animated loader (circular)
- Text: "Artify Studio — Turn Images into Art Instantly"
- Transition: Auto navigates to Home Screen after 3 seconds

### 🏠 2. Home Screen
**Purpose:** Main Dashboard (Start screen)

**Layout:**
- **Top Bar:**
  - Left: 🔙 (Back button — disabled on Home)
  - Center: "Artify Studio"
  - Right: ☰ (Hamburger drawer menu)

- **Body:**
  - Upload Image Section with "+" button and preview
  - Text: "Select a conversion type below:"
  - **Conversion Cards (Grid View):**
    - 🖊️ Pencil Sketch
    - 🎨 Colored Sketch
    - 🐢 Turtle Drawing
    - 🧩 Turtle + Color Graphics
    - 🧠 AI Filter (Future expansion)

- **Bottom Navigation Bar (5 Essential Buttons):**
  1. 🏠 Home
  2. 🖼️ My Creations
  3. 🔄 Convert
  4. ⚙️ Settings
  5. 👤 Profile

### 🎛️ 3. Conversion Type Screen
**Purpose:** User selects and customizes the conversion mode

**UI Components:**
- **Top Bar:** 🔙 Back | Title: "Select Conversion Style" | ☰ Drawer
- **Body (List of cards):**
  - Pencil Sketch → OpenCV (grayscale + blur + dodge)
  - Color Sketch → OpenCV (bilateral + color merge)
  - Turtle Drawing (Mono) → turtle + sketchpy
  - Turtle Drawing (Color) → colored path using turtle
  - Custom Mode (Advanced) → manual options (sliders, filters)
- Each card → "Preview" + "Convert" button

### 🧠 4. Output Preview Screen
**Purpose:** Show preview of converted image/art

**UI Components:**
- **Top Bar:** Back | Title: "Preview Result" | Save/Share icons
- **Image Display Area**
- **Buttons below image:**
  - 🔍 Zoom
  - 🔄 Re-Convert
  - 💾 Save
  - 📤 Share
  - 🎨 Apply Another Filter
- **Bottom Navigation:** Same 5-button persistent bar

### ⚙️ 5. Settings Screen
**Purpose:** Manage app appearance and preferences

**Options:**
- 🧰 Change Theme (Dark / Light)
- 🗂️ Output Folder
- 🌐 Language
- 🔊 Sound Effects (On/Off)
- 📦 Library Updates

### 📁 6. My Creations Screen
**Purpose:** Gallery of previously generated images

**UI Components:**
- Grid gallery (thumbnails)
- Tap → open Preview
- Long press → delete / share options

### 👤 7. Profile Screen
**Purpose:** Basic user info or customization

**Components:**
- Avatar + username
- Stats: "Images Created", "Filters Used", etc.
- Buttons: "Rate App", "Feedback", "Logout"

## ☰ Drawer Menu Specifications

**Items:**
- 🏠 Home
- 📁 My Creations
- ⚙️ Settings
- 🧠 Help / Tutorials
- 💬 Feedback
- 🔒 Privacy Policy
- ❌ Exit App

## 🧱 Bottom Navigation Details

**Persistent 5-button navigation:**
1. **🏠 Home** - Main dashboard
2. **🖼️ My Creations** - Gallery view
3. **🔄 Convert** - Quick conversion access
4. **⚙️ Settings** - App preferences
5. **👤 Profile** - User account/stats

## 🧩 Complete Features List

### Core Features
- ✅ Upload any image (JPG, PNG, BMP, etc.)
- ✅ Convert image to:
  - Pencil Sketch (grayscale & color variants)
  - Turtle graphics outline
  - Sketchpy drawing (realistic artist sketch)
  - OpenCV artistic filters
- ✅ Live Preview functionality
- ✅ Save/Share output capabilities
- ✅ Gallery view (My Creations)
- ✅ Theme switching (Dark/Light modes)

### Advanced Features
- 🎨 Multiple conversion algorithms per type
- 🔄 Real-time preview updates
- 📤 Export in multiple formats
- 🗂️ Organized output management
- 🧠 AI Filter preparation (future expansion)

## ⚙️ Functional Logic Flow

```mermaid
graph TD
    A[Upload Image] --> B[Store in /temp/]
    B --> C[Choose Filter Type]
    C --> D[Select Conversion Function]
    D --> E[Process with Library]
    E --> F[OpenCV/Turtle/Sketchpy Processing]
    F --> G[Generate Preview]
    G --> H[Show Preview/Animation]
    H --> I[User Review]
    I --> J{Save?}
    J -->|Yes| K[Save to /artify_output/]
    J -->|No| L[Re-Convert Option]
    K --> M[Optional: Share]
    L --> C
```

**Processing Pipeline:**
1. **Upload Image** → stored in `/temp/`
2. **Choose Filter** → selected type sets conversion function
3. **Process with Library** → (OpenCV, Turtle, Sketchpy)
4. **Preview Output** → show image / animation
5. **Save Output** → to `/artify_output/`
6. **Optional: Share** → WhatsApp, Email, etc.

## 🧱 UI/UX Elements Summary

| Element | Function |
|---------|----------|
| Back Button (←) | Return to previous screen |
| Hamburger ☰ | Opens drawer on right |
| Bottom Nav Bar | Persistent quick navigation |
| Floating Action Button | Quick upload/conversion (optional) |
| Cards | Conversion type visual selection |
| Sliders | Adjust sketch depth, contrast, etc. (optional) |
| Popups | Confirmations, alerts |
| Progress Bar | Shows conversion progress |

## 📁 Project Structure

```
artify_studio/
├── __init__.py
├── main.py                    # Main application entry point
├── ui/                        # UI components
│   └── __init__.py
├── converters/                # Conversion modules
│   ├── __init__.py
│   ├── pencil_sketch.py      # OpenCV pencil sketch conversion
│   ├── colored_sketch.py     # OpenCV colored sketch conversion
│   └── turtle_graphics.py    # Turtle graphics conversion
└── utils/                     # Utility functions
    └── __init__.py

assets/                        # Static assets
├── __init__.py
├── images/                    # Image assets
├── icons/                     # Icon assets
└── styles/                    # Style definitions

config/                        # Configuration files
└── __init__.py

docs/                         # Documentation
└── __init__.py

tests/                        # Test files
└── __init__.py

output/                       # Generated artwork
├── __init__.py
├── pencil_sketches/         # Pencil sketch outputs
├── colored_sketches/        # Colored sketch outputs
└── turtle_graphics/         # Turtle graphics outputs

# Root level files
setup.py                      # Package setup
requirements.txt              # Dependencies
.gitignore                   # Git ignore rules
README.md                    # Project readme
plan.md                      # This comprehensive plan
```

## 🎯 Design Philosophy

- **Modern Material Design:** Clean, card-based interface
- **Responsive Layout:** Works across different screen sizes
- **Intuitive Navigation:** Clear visual hierarchy and navigation patterns
- **Performance Focused:** Efficient image processing and caching
- **User-Centric:** Simple workflows for complex artistic transformations

## 🚀 Implementation Priority

1. **Phase 1:** Core structure and basic UI framework
2. **Phase 2:** Image upload and basic conversion (Pencil Sketch)
3. **Phase 3:** Additional conversion types (Colored Sketch, Turtle Graphics)
4. **Phase 4:** Advanced features (preview, gallery, themes)
5. **Phase 5:** Polish and optimization

This plan serves as the single source of truth for the entire Artify Studio project specification.