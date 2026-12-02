# Life Tree – Project Specification

**Status:** Initial baseline – requirements consolidation pending

## 1. Project purpose

Life Tree is a genealogy application intended to support the recording, management, investigation and visualization of genealogical information.

The project aims to provide a suitable foundation for individual genealogical research and collaborative genealogical work.

## 2. Operating model

Life Tree is intended to be self-hosted.

The project developer provides the application source code, documentation and installation guidance as the project develops.

Users or installation operators are responsible for providing and operating their own infrastructure.

The project developer does not provide a central PostgreSQL service.

## 3. Domain-driven development

Domain requirements determine the technical implementation.

Genealogical concepts and requirements must be understood independently of database structures, programming languages and implementation details.

The detailed domain model is subject to ongoing investigation.

## 4. Privacy and trust

Privacy and the responsible handling of genealogical information are fundamental project requirements.

Private genealogical information must be protected against unauthorized access.

The protection of private genealogical content must not depend solely on trust in the installation operator.

Real genealogical data remains within the respective private environment and must not be published in the public repository.

Technical security requirements are documented in TECHNICAL.md and future dedicated security specifications.

## 5. Project knowledge

The Life Tree ChatGPT Space serves as the collaborative ideas lab.

Confirmed requirements and decisions are transferred to the appropriate repository documents following the established approval process.

## 6. Requirements consolidation

Extensive domain investigations have already been conducted.

Their results must be reconciled with the available project documentation before being incorporated into the binding specifications.

This initial document does not constitute a complete domain specification.

The remaining consolidation work is tracked in TODO.md.
