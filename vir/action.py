import text_to_speech
import speech_to_text
import datetime
import webbrowser
import weather

def Action(data):

    user_data = data.lower()

    if "what is your name" in user_data:
        text_to_speech.text_to_speech("my name is virtual assistant")
        return "my name is desktop assistant"

    elif "hello" in user_data or "hii" in user_data:
        text_to_speech.text_to_speech("hello, how can i help you")
        return "hello, how can i help you"

    elif "how are you" in user_data:
        text_to_speech.text_to_speech("am good, how are you")
        return "am good, how are you"

    elif "what is the time now" in user_data:
        current_time = datetime.datetime.now()
        time =(str)(current_time) + "hour:", (str)(current_time .minute) + "minute"
        text_to_speech.text_to_speech(time)
        return time

    elif "shutdown the laptop" in user_data:
        text_to_speech.text_to_speech("ok switching of your laptop")
        return "ok sir"

    elif "play music" in user_data:
        webbrowser.open("https://gaana.com/")
        text_to_speech.text_to_speech("opening music application")
        return "opening music application"

    elif "open youtube" in user_data:
        webbrowser.open("https://youtube.com/")
        text_to_speech.text_to_speech("opening youtube")
        return "opening youtube"

    elif "open google" in user_data:
        webbrowser.open("https://google.com/")
        text_to_speech.text_to_speech("opening google")
        return "opening google"

    elif "open whatsapp" in user_data:
        webbrowser.open("https://whatsapp.com/")
        text_to_speech.text_to_speech("opening whatsapp")
        return "opening whatsapp"

    elif "weather" in user_data:
        ans = weather.weather()
        text_to_speech.text_to_speech(ans)
        return ans


    else:
        text_to_speech.text_to_speech("am not able to understanding you")
        return "am not able to understanding you"