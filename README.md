
# Fintech Sentiment Analysis Pipeline

This project showcases a proof-of-concept data pipeline that transforms unstructured video discourse on Fintech into structured, actionable insights.


This repository demonstrates a full-stack data processing workflow, highlighting skills in API integration, data processing, and critical analysis using Natural Language Processing (NLP).



## Project Status

- [ ] Video Collection (Youtube API)
- [x] Video Processing (extraction) 
- [x] Audio Processing (transcription) 
- [?] Natural Language Processing (analysis) 
- [ ] Batch Processing



## The Data Pipeline

The project follows a modular, multi-stage data processing pipeline designed for maintainability and scalability.

`Video Source` → `Audio Extraction` → `Transcription` → `NLP Analysis` 

1.  **Video Source:** Dump videos based on keywords (e.g., "fintech," "digital banking") using the **YouTube Data API**.

2.  **Video/Audio Processing:** Extracts the audio track from a video file using `moviepy`.
3.  **Audio Transcription:** Converts the audio into a text transcript using the **Google Cloud Speech-to-Text API**.
4.  **Natural Language Processing:** Performs a first-pass analysis on the transcript using the **Google Cloud Natural Language API** to establish a baseline for sentiment, entity, and topic extraction.


## Core Research Questions

This project uses NLP to answer the following fundamental questions, which are vital for any product or research team in the fintech space:

1.  **Overall Sentiment:** What is the general tone of the discourse? (Positive, Negative, Neutral)

2.  **Key Topics:** What specific features or topics are they talking about? (Entity Analysis)

3.  **Praises & Pain Points:** What specific topics are associated with positive or negative sentiment? (Entity-Sentiment Analysis)

4.  **Content Theme:** What is the main subject of the video? (Content Classification)


## Case Study: 


To demonstrate the pipeline and its limitations, we analyze a short clip of **Jamie Dimon, CEO of JPMorgan Chase**, discussing the threat of technology to traditional banking. 

**Video Source:** [YouTube Shorts - Jamie Dimon on Banking vs. Tech](https://www.youtube.com/shorts/_a5SDfNACd8)

### Full Transcript Snippet (`results/audio.json`)
> "Bill Gates once said banking is necessary. Banks are not... he was dead wrong... but he's not wrong that technology changes everything... it's very possible that some tech thing... disintermediates a piece of that... I would be against unfair use of their position to dominate us in a business"

### NLP Analysis (`results/summary.json`)
The following JSON is the raw output from the Google Natural Language API.

```python
{
"overall_sentiment": {
    "score": -0.7,
    "magnitude": 0.7
  },
  "content_categories": [
    {
      "name": "/Finance/Banking",
      "confidence": 0.57
    },
    {
      "name": "/Business & Industrial",
      "confidence": 0.52
    }
  ],
  "praises": [],
  "pain_points": [],
  "key_topics": [
    { "topic": "money", "mentions": 4 },
    { "topic": "banks", "mentions": 3 },
    { "topic": "tech", "mentions": 3 },
    { "topic": "fintech", "mentions": 2 },
    { "topic": "bill gates", "mentions": 1 },
    { "topic": "payment systems", "mentions": 1 }
    ...
  ]
}
```
### Critical Findings
This analysis perfectly illustrates the performance gap of general-purpose APIs in specialized domains.

✅**What the model got right**: 

The **Content Classification** (`/Finance/Banking`) and the extraction of high-level **Key Topics** (`banks`, `tech`) are accurate. The model correctly identified the subject matter.

❌**Where the model failed (Entity-Sentiment)**: 

The model completely failed to identify specific `Praises` and `Pain Points`. It missed that the speaker is positive about "technology" but expresses a clear concern ("pain point") about the "unfair use" of power by "big tech." This is the most valuable insight in the text, and the API missed it.

### Conclusion and Future Work
This case study proves that while general APIs are useful for a first pass, they are insufficient for deep, strategic analysis. This finding validates the need for a custom, domain-specific NLP model.



