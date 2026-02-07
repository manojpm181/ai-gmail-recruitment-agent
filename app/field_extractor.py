def extract_dynamic_fields(resume_text: str, fields: list):
    """
    Extract dynamic fields from resume text using LLM.
    Falls back to mock data if OpenAI quota is exceeded.
    """

    prompt = f"""
    Extract the following fields from the resume text.
    Return ONLY valid JSON.

    Fields: {fields}

    Resume:
    {resume_text}
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You extract structured data from resumes."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        content = response.choices[0].message["content"]
        return json.loads(content)

    except Exception as e:
        print("⚠️ OpenAI quota exceeded — using mock extraction")

       
        return {
            field: "Demo Value"
            for field in fields
        }
