# import streamlit as st
# from dotenv import load_dotenv

# load_dotenv()
# import os
# import google.generativeai as genai

# from youtube_transcript_api import YouTubeTranscriptApi
# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# prompt="""You are Youtube Video summarizer. You will be taking the transcript text 
# and summarizing the entire video and providing the important summary in points within 250 words.
# Please provide the summary of the text given:"""

# ##getting the transcript data from yt videos 
# def extract_transcript_details(youtube_video_url):
#     try:
#         video_id=youtube_video_url.split("=")[1]

#         transcript_text=  YouTubeTranscriptApi.get_transcript(video_id)

#         transcript = ""
#         for i in transcript_text:
#             transcript +=" " + i["text"]

#         return transcript    

#     except Exception as e:
#         raise e

# ## getting the summary based on the prompt from google gemini pro
# def generate_gemini_content(transcript_text, prompt):
#     model = genai.GenerativeModel("gemini-pro")
#     response=model.generate_content(prompt + transcript_text)
#     return response.text

# st.title("Youtube transcript to detailed notes converter")
# youtube_link = st.text_input("Enter youtube video link:")

# if youtube_link:
#     video_id = youtube_link.split("=")[1]
#     print(video_id)
#     st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg", use_container_width = True)

# if st.button("Get Detailed Notes"):
#     transcript_text = extract_transcript_details(youtube_link)

#     if transcript_text:
#         summary = generate_gemini_content(transcript_text, prompt)
#         st.markdown("## Detailed Notes:")
#         st.write(summary)

import streamlit as st
import google.generativeai as genai
from youtube_transcript_api import YouTubeTranscriptApi, NoTranscriptFound, TranscriptsDisabled

# ----------------- Configure Google Gemini -----------------
# Use your API key directly
genai.configure(api_key="AIzaSyBmyyTcBdTZ4ZlbgjJRGK37DqMfkmfrOSI")

# ----------------- Prompt Template -----------------
prompt_template = """You are a YouTube Video Summarizer.
You will take the transcript text (or content from the video) 
and summarize the entire video, providing the important summary 
in bullet points within 250 words.
Here is the text:
"""

# ----------------- Function: Get Transcript -----------------
def extract_transcript(youtube_url):
    try:
        video_id = youtube_url.split("v=")[1].split("&")[0]
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id, languages=["en"])
        transcript_text = " ".join([x["text"] for x in transcript_list])
        return transcript_text
    except (NoTranscriptFound, TranscriptsDisabled):
        return None
    except Exception as e:
        return f"Error extracting transcript: {str(e)}"

# ----------------- Function: Generate Summary -----------------
def generate_summary(transcript, youtube_url):
    model = genai.GenerativeModel("text-bison-001")  # Stable and supported model
    try:
        if transcript:
            response = model.generate_content(prompt_template + transcript)
        else:
            # No transcript, summarize using video link context
            response = model.generate_content(
                f"You are a YouTube Video Summarizer. The video link is: {youtube_url}. "
                "Analyze this video and provide a detailed summary in bullet points within 250 words."
            )
        return response.text
    except Exception as e:
        return f"Error generating summary: {str(e)}"

# ----------------- Streamlit UI -----------------
st.title("🎥 YouTube Video Summarizer / Notes Generator")

youtube_link = st.text_input("🔗 Enter YouTube video link:")

if youtube_link:
    try:
        video_id = youtube_link.split("v=")[1].split("&")[0]
        st.image(f"http://img.youtube.com/vi/{video_id}/0.jpg", width=500)
    except:
        st.warning("Invalid YouTube URL format.")

if st.button("✨ Get Summary / Notes"):
    with st.spinner("Processing..."):
        transcript = extract_transcript(youtube_link)
        summary = generate_summary(transcript, youtube_link)
        st.markdown("## 📝 Detailed Notes / Summary:")
        st.write(summary)
