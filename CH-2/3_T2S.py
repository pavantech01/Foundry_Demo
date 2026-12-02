import azure.cognitiveservices.speech as speechsdk
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('./.env', override=True)

key = os.environ.get("API_KEY", "")
endpoint_url = "https://foundrypavanws.cognitiveservices.azure.com/"

from urllib.parse import urlparse

parsed = urlparse(endpoint_url)
base_endpoint = f"{parsed.scheme}://{parsed.netloc}"

speech_key = os.environ.get("AZURE_SPEECH_KEY", key)
speech_config = speechsdk.SpeechConfig(subscription=speech_key, endpoint=base_endpoint)
speech_config.speech_synthesis_voice_name = "en-US-Andrew:DragonHDLatestNeural"

# use the default speaker as audio output.
speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config)

# text = "Hello, welcome to Azure AI Foundry!"
text = """[reassuring] Thank you for reaching out to us today—I'm here to help resolve this as quickly as possible.
[concerned] I understand how inconvenient this situation must be, especially when it impacts your plans.
[cautious] Let me verify the details to make sure I give you the most accurate information.
[frustrated] I see why this delay would be upsetting, and I sincerely apologize for the trouble.
[determined] I will escalate this request and make sure you receive an update shortly.
[relieved] I'm glad we could find a solution that works for you today.
[sighing] Thank you for your patience while we worked through this together."""

result = speech_synthesizer.speak_text_async(text).get()

# Check result
if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
    print("Speech synthesized for text [{}]".format(text))
elif result.reason == speechsdk.ResultReason.Canceled:
    cancellation_details = result.cancellation_details
    print("Speech synthesis canceled: {}".format(cancellation_details.reason))
    if cancellation_details.reason == speechsdk.CancellationReason.Error:
        print("Error details: {}".format(cancellation_details.error_details))
