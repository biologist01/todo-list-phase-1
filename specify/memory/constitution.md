<!-- SYNC IMPACT REPORT
Version change: 1.0.0 → 1.1.0 (major update for new application type)
Modified principles: All principles updated to reflect console-based Python app
Added sections: Console-specific principles, Python-specific guidelines, In-memory data requirements
Removed sections: Web-specific principles (authentication, monetization)
Templates requiring updates:
  - ✅ .specify/templates/plan-template.md (Constitution Check section updated)
  - ✅ .specify/templates/spec-template.md (Requirements section updated)
  - ✅ .specify/templates/tasks-template.md (Task categorization updated)
  - ✅ .specify/templates/commands/*.md (Updated to remove web-specific references)
Follow-up TODOs: None
-->

# Console-Based Python Todo Application Constitution

## Core Principles

### I. Console-First Design
The application MUST run entirely in the terminal with a clear, intuitive command-line interface. All user interactions MUST be designed for console input/output. The interface MUST provide clear prompts and readable output formatting. Rationale: To ensure the application is focused on console-based interaction and provides a good user experience in terminal environments.

### II. In-Memory Data Only
The application MUST use only in-memory data structures for task storage with no persistent storage (no database, no file system, no external storage). Data persistence MUST be limited to the application session lifetime. All data handling MUST be efficient in memory without external dependencies. Rationale: To maintain simplicity and focus on core Python programming concepts without the complexity of data persistence.

### III. Python-First Implementation
All code MUST be written in Python using standard library functions and features. Code MUST follow Python best practices, PEP 8 style guidelines, and idiomatic Python patterns. The application MUST be compatible with Python 3.8+ and avoid unnecessary dependencies. Rationale: To ensure the application serves as a good learning example for Python programming and follows language conventions.

### IV. Test-First (NON-NEGOTIABLE)
Every feature MUST have tests written before implementation. Tests MUST fail initially, then pass after implementation. All code MUST include unit tests for functions and integration tests for user flows. Rationale: To ensure reliability and maintainability while providing learning examples for beginners.

### V. Clean Code Standards
All code MUST follow consistent formatting and naming conventions (PEP 8). Functions MUST have single responsibilities and clear, descriptive names. Code MUST include minimal, necessary comments that explain "why" not "what". Error handling MUST be comprehensive and user-friendly. Rationale: To maintain high code quality and readability for educational purposes.

### VI. Beginner-Friendly Design
The application MUST prioritize simplicity and clarity over advanced features. Code structure MUST be logical with clear function separation. User interactions MUST be intuitive with helpful error messages. The codebase MUST serve as an excellent learning example for Python beginners. Rationale: To ensure the application remains accessible and educational for new Python developers.

## Scope Boundaries

**In Scope:**
- Console-based task creation, editing, and deletion
- Task completion marking
- Task listing and filtering
- In-memory data management
- Command-line argument parsing
- Proper error handling and user feedback

**Out of Scope:**
- Database integration or file persistence
- Web interface or GUI components
- Network connectivity or API calls
- User authentication or accounts
- Payment processing or monetization features
- Third-party integrations
- Advanced reporting or analytics

## Development Philosophy

- **Start Simple**: Implement core console functionality first, add enhancements only if they don't compromise simplicity
- **Beginner-First**: Every feature and code decision MUST consider the beginner Python developer experience
- **YAGNI (You Aren't Gonna Need It)**: Resist feature creep and unnecessary complexity
- **Console-Optimized**: All features MUST work well in terminal environments
- **GitHub Deployable**: Code MUST be ready for easy GitHub repository with clear documentation

## Quality Standards

- **Code Readability**: Prioritize clear, understandable Python code over clever optimizations
- **Minimal Bugs**: All features MUST be thoroughly tested before merging
- **Consistent Structure**: Maintain organized file structure and consistent patterns
- **Documentation**: Include minimal but sufficient documentation for understanding
- **Error Handling**: Proper error handling with user-friendly messages

## Governance

This constitution supersedes all other development practices for this project. Any changes to these principles require explicit amendment documentation. All pull requests and code reviews MUST verify compliance with these principles. All features and implementations MUST be evaluated against the core goal of providing a reliable, simple, beginner-friendly console-based Python task management application.

**Version**: 1.1.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01