# Sousa Borges Sistema

## Overview

Sousa Borges Sistema is an internal automation system built exclusively for employees of Sousa Borges Advocacia law firm. The system provides three main modules: receipt generation (SousaBot 1), contract and power of attorney generation (SousaBot 2), and document conversion (SousaBot 3). The application streamlines legal document creation with automated validation, formatting, and generation capabilities tailored specifically for Brazilian legal requirements.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: Pure HTML5/CSS3/JavaScript with Bootstrap 5.3.0 for responsive design
- **Styling**: Clean minimalist design with black/white color scheme and gold accents (#DAA520)
- **Typography**: Inter/Poppins font family with Apple-style typography for modern appearance
- **Layout Pattern**: Mobile-first responsive design with fixed navigation header
- **Module Organization**: Three separate modules with dedicated JavaScript files and component-based structure

### Backend Architecture
- **Framework**: Flask (Python) with modular route organization
- **Application Structure**: Single app instance with routes separated into dedicated modules
- **Session Management**: Flask sessions with configurable secret key via environment variables
- **Template Engine**: Jinja2 templating with base template inheritance pattern
- **Static Assets**: Organized CSS and JavaScript files with module-specific scripts

### Business Logic Components
- **CPF Validation**: Brazilian tax ID validation with complete digit verification algorithm
- **Currency Conversion**: Number-to-Portuguese-text conversion for legal documents with proper singular/plural handling
- **Date Formatting**: Brazilian date format handling and automatic current date setting
- **Document Generation**: Receipt template generation with standardized legal format for law firm

### Security Architecture
- **Input Validation**: Client-side and server-side validation for all form inputs
- **File Upload Security**: File type validation and size restrictions for document conversion
- **Session Security**: Environment-based secret key configuration
- **XSS Prevention**: Template auto-escaping and input sanitization

## External Dependencies

### Core Dependencies
- **Flask**: Python web framework for backend API and routing
- **Bootstrap 5.3.0**: CSS framework via CDN for responsive UI components
- **Font Awesome 6.4.0**: Icon library via CDN for consistent iconography
- **Google Fonts (Inter)**: Typography via CDN for modern font styling

### Browser APIs
- **FileReader API**: For client-side file reading and processing in document converter
- **Local Storage**: For temporary data persistence during document generation
- **Print API**: For document printing functionality across all modules

### Business Logic Dependencies
- **Python datetime**: For date handling and formatting in Brazilian format
- **Python re**: For CPF validation and text processing
- **Python decimal**: For precise currency calculations and formatting