
import json
import os
from google.cloud import language_v1


# -------------------------- SETUP --------------------------
# This section configures the environment for the Google Cloud client.
# Set the environment variable to point to your API key file.
# The Google Cloud client libraries automatically use this variable for authentication.

try:
    os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'api-key.json'
    # Instantiates the Language client
    client = language_v1.LanguageServiceClient()
    
except Exception as e:
    print("Error initializing Google Cloud client. Make sure 'api-key.json' is in the correct directory.")
    print(f"Error details: {e}")
    exit() # Exit the script if the client can't be created.

# -------------------------- CORE FUNCTIONS --------------------------

def extract_transcript(json_filepath):
    """
    Reads a saved JSON response file, extracts the relevant information
    """

    # Open and load the JSON data from the file
    with open(json_filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # --- EXTRACT THE INFORMATION YOU NEED ---
    
    # total_confidence = 0

    best_alternative = []
    for result in data['results']:
        # The structure is results -> alternatives -> transcript/confidence
        # We check if 'alternatives' exists and is not empty
        if 'alternatives' in result and result['alternatives']:
            best_alternative.append(result['alternatives'][0])
                
    # Extract the transcript text from each dictionary and combine them into one
    final_text = ''.join([alt.get('transcript', '') for alt in best_alternative])

    # Display the transcript
    if final_text:
        print("\n--- Full Transcript ---")
        print(final_text,'\n')
        return final_text
    else:
        print("[No transcript found]")
        return None

        # TODO: Extract the confidence score if available

def analyze_text_with_google_nlp(text):
    """
    Calls the Google NLP API to analyze sentiment, entities, and entity sentiment.
    """

    # Initialize the Natural Language client
    client = language_v1.LanguageServiceClient()
    document = {
        "content": text,
        "type_": language_v1.Document.Type.PLAIN_TEXT,
    }

    features = {
        "extract_entities": True,
        "extract_document_sentiment": True,
        "extract_entity_sentiment": True,
        'classify_text': True,
    }

    encoding_type = language_v1.EncodingType.UTF8

    print("-" * 50)
    print("Calling Google Natural Language API ...")

    try:
        response = client.annotate_text(
            request={'document': document, 'features': features, 'encoding_type': encoding_type})
        print("Analysis complete.")

        return response

    except Exception as e:
            print(f"Error calling the Natural Language API : {e}")
            return None


def generate_summary(transcript, analysis_response):
    """
    Generates a summary report based on the NLP analysis response.
    """
    sentiment = analysis_response.document_sentiment
    entities = analysis_response.entities
    categories = analysis_response.categories

    praises, pain_points, topics = [], [], {}

    for entity in entities:
        # Aggregate topics and their mention counts
        topic_key = entity.name.lower()
        if topic_key not in topics:
            topics[topic_key] = {'count': 0, 'type': entity.type_.name}
        topics[topic_key]['count'] += len(entity.mentions)

        # Identify significant praises and pain points
        if entity.sentiment.score > 0 and entity.sentiment.magnitude > 0:
            praises.append({'name': entity.name, 'score': round(entity.sentiment.score, 2)})
        elif entity.sentiment.score < 0 and entity.sentiment.magnitude > 0:
            pain_points.append({'name': entity.name, 'score': round(entity.sentiment.score, 2)})

    # Sort the results for clarity
    praises.sort(key=lambda x: x['score'], reverse=True)
    pain_points.sort(key=lambda x: x['score'])
    # Convert topics dict to a sorted list
    sorted_topics = sorted(topics.items(), key=lambda item: item[1]['count'], reverse=True)

    # Process the extracted categories into a clean list of dictionaries
    processed_categories = [
        {'name': category.name, 'confidence': round(category.confidence, 2)}
        for category in categories
    ]

    # Build the final structured dictionary
    analysis_data = {
        "metadata": {
            "source": "Youtube Fintech Video",
            "analysis_type": "Entity Sentiment, Sentiment, and Content Classification"
        },
        "overall_sentiment": {
            "score": round(sentiment.score, 2),
            "magnitude": round(sentiment.magnitude, 2)
        },
        "content_categories": processed_categories,
        "praises": praises,
        "pain_points": pain_points,
        "key_topics": [
            {"topic": topic, "mentions": data['count'], "type": data['type']}
            for topic, data in sorted_topics
        ],
        "full_transcript": transcript
    }
    
    return analysis_data


# --- MAIN EXECUTION BLOCK ---
if __name__ == "__main__":

    json_filepath = 'results/audio.json'
    text = extract_transcript(json_filepath)
    analysis_response = analyze_text_with_google_nlp(text)

    summary = generate_summary(text, analysis_response)

    # Save the summary to a JSON file
    output_filepath = 'results/summary.json'
    with open(output_filepath, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
        print(f"\nSummary saved to {output_filepath}")

    

    
      

    
