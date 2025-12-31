<!-- SYNC IMPACT REPORT
Version change: N/A (initial creation) → 1.0.0
Modified principles: N/A
Added sections: All sections (initial constitution creation)
Removed sections: N/A
Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
  - .specify/templates/commands/*.md: ⚠ pending
Follow-up TODOs: None
-->

# Phase I – Todo In-Memory Python Console App Constitution

## Core Principles

### I. Strict Spec-Driven Development
All development must follow the Agentic Dev Stack workflow: specification first, then plan, then task breakdown, then implementation. No code should be written without prior specification, and all implementation must strictly adhere to the defined specification.

### II. No Manual Coding
All code must be generated via Claude Code. No manual coding is permitted. All implementation work must be done using Claude Code without any direct human code editing to demonstrate the agentic development workflow.

### III. Agentic Dev Stack Compliance
The development workflow must strictly follow: write specification → generate plan → break into tasks → implement using Claude Code. Each stage must be documented and traceable to demonstrate the complete workflow for hackathon judges.

### IV. Clean Code Principles
All generated code must follow clean code principles: single responsibility, meaningful naming, appropriate abstraction levels, and maintainable structure. Code clarity and correctness are mandatory requirements.

### V. In-Memory Data Storage Only
The application must store all data in memory only with no external databases or file persistence. This constraint ensures a simple, focused implementation that meets the hackathon requirements.

### VI. Console-Based User Interaction
The application must be console-based only with no GUI or web interface. All user interactions must occur through command-line interface for simplicity and focus on core functionality.

## Technology Stack Requirements

- Python 3.13+ as the primary development language
- UV for environment and dependency management
- Claude Code for all implementation work
- Spec-Kit Plus for specification management
- Standard Python libraries only (no external frameworks beyond requirements)

## Development Workflow

- All features must be implemented following the Agentic Dev Stack workflow
- Specifications must be complete before any implementation begins
- Tasks must be broken down into testable, implementable units
- Implementation must be done exclusively through Claude Code
- All deliverables must be produced as specified in the project requirements
- Code quality and correctness must be verified at each stage

## Governance

This constitution governs all development activities for the Phase I – Todo In-Memory Python Console App project. All team members must adhere to these principles and constraints. Any deviations must be documented and approved. All code commits, pull requests, and reviews must verify compliance with these principles. The Agentic Dev Stack workflow must be followed and documented throughout the project lifecycle.

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27