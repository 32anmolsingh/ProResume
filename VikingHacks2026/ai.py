import base64
from openai import OpenAI

client = OpenAI()

def responseResumedoer(file):
    """
    Accepts an uploaded JPEG/PNG resume, sends it to the OpenAI Images Edit API,
    and returns a new modernized resume image.
    """

    # Save the uploaded file temporarily
    input_path = "static/images/resume_input.png"
    file.save(input_path)

    # Open the file and call the edit endpoint
    with open(input_path, "rb") as f:
        result = client.images.edit(
            model="gpt-image-1",
            image=f,  # uploaded resume image
            prompt="""
                Remake this resume into a modern, visually appealing design.
                - Clean, modern layout
                - Subtle color accents
                - Strong typography
                - Professional formatting
                - Improve wording and bullet points
            """,
            size="1024x1024"
        )

    # Get the returned image
    output_base64 = result.data[0].b64_json
    output_bytes = base64.b64decode(output_base64)

    # Save edited image
    output_path = "static/images/resume.png"
    with open(output_path, "wb") as f:
        f.write(output_bytes)

    return "resume.png"

def resumeGenerator(data):
    prompt = f"""
    Create a visually appealing, modern, and slightly colorful professional resume based on the following user data.

    User Data:
    {data}

    Design Style:
    - Clean, modern, and visually engaging (not boring or plain)
    - Use a tasteful color palette (e.g., soft blues, subtle gradients, or a muted accent color)
    - Include light design elements like section dividers, subtle icons, or background accents
    - Maintain strong readability and professionalism at all times

    Layout:
    - Portrait resume layout
    - Clear sections: Header, Summary, Experience, Skills
    - Large, bold name at the top
    - Organized spacing with clear hierarchy
    - Use columns or subtle layout structure if it improves clarity

    Typography:
    - Modern fonts with hierarchy (bold headings, clean body text)
    - Good spacing and alignment
    - Easy to scan quickly

    Content Rules:
    - Rewrite content to sound polished, confident, and results-driven
    - Turn experience into impactful bullet points
    - Use action verbs and measurable outcomes when possible
    - Adapt tone based on experience level

    Visual Balance:
    - Do NOT overcrowd the design
    - Keep it sleek and elegant, not flashy
    - Avoid excessive graphics or loud colors

    Output:
    - A high-quality resume image
    - Professional but visually attractive
    - No extra text outside the resume
    """

    result = client.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )

    # Get base64 image
    image_base64 = result.data[0].b64_json

    # Convert to file
    image_bytes = base64.b64decode(image_base64)

    with open("static/images/resume.png", "wb") as f:
        f.write(image_bytes)

    return "resume.png"

def addMore(features):
    # Ensure folder exists
    input_path = "static/images/resume_input.png"
    output_filename = "resume.png"
    output_path = f"static/images/{output_filename}"

    # Save uploaded file

    # Generate edited resume
    with open(input_path, "rb") as f:
        result = client.images.edit(
            model="gpt-image-1",
            image=f,
            prompt=f"""
        You are redesigning an existing resume.

        Instructions:
        - Improve the visual design to be modern and professional
        - Keep all original content but rewrite it to sound stronger and more impactful
        - Add the following improvements: {features}

        Design Style:
        - Clean layout with clear sections (Header, Summary, Experience, Skills)
        - Use subtle colors and modern typography
        - Improve spacing, alignment, and readability
        - Make the name prominent at the top

        Content Improvements:
        - Turn experience into strong bullet points
        - Use action verbs and measurable results
        - Keep it concise and professional

        Output:
        - A polished, visually improved resume image
        - Maintain realism (looks like a real resume)
        - Do not add unrelated content
        """,
            size="1024x1024"
        )

    # Decode image
    image_base64 = result.data[0].b64_json
    image_bytes = base64.b64decode(image_base64)

    # Save FINAL image (this is what you want)
    with open(output_path, "wb") as f:
        f.write(image_bytes)

    # ✅ Return JUST filename (best practice)
    return output_filename
