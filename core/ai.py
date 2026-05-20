from transformers import pipeline

model = pipeline("summarization", model="facebook/bart-large-cnn")


def summarize(subject, sender, body):
    try:
        text = f"From: {sender}\nSubject: {subject}\n\n{body}"
        text = text[:2000]

        result = model(text, max_length=120, min_length=30, do_sample=False)

        return result[0]["summary_text"]

    except Exception as e:
        return f"AI Error: {str(e)}"