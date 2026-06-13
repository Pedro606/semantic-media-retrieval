# Semantic Media Retrieval

Semantic media retrieval pipeline that combines Natural Language Processing and media APIs to automatically discover relevant visual assets from a script.

## Overview

The system reads a script, extracts the most relevant concepts using sentence embeddings and semantic similarity, then retrieves matching media assets through the Pexels API.

## Architecture

Script
↓
Sentence Embeddings
↓
Semantic Similarity
↓
Keyword Ranking
↓
Pexels API Search
↓
Image & Video Retrieval

## Features

- Semantic keyword extraction
- Sentence Transformers integration
- Embedding similarity search
- Pexels API integration
- Media filtering
- Duplicate prevention
- Historical tracking
- Automated media retrieval

## Technologies

- Python
- NLP
- Sentence Transformers
- PyTorch
- REST APIs
- Pexels API
- Media Processing

## Skills Demonstrated

- Natural Language Processing
- Semantic Search
- Machine Learning
- API Integration
- Automation
- Data Engineering
- Software Architecture

## Installation

```bash
pip install -r requirements.txt
```

## Execution

```bash
python -m src.main
```