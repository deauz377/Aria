import speech_recognition as sr

print('Testing speech recognition and microphone...')

try:
    r = sr.Recognizer()
    print('✓ Recognizer created successfully')

    with sr.Microphone() as source:
        print('✓ Microphone access successful')
        print('Testing audio capture...')
        r.adjust_for_ambient_noise(source, duration=1)
        print('✓ Ambient noise adjustment completed')
        print('Say something...')
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
        print('✓ Audio captured')

    print('Testing Google recognition...')
    text = r.recognize_google(audio)
    print(f'✓ Recognition successful: "{text}"')

except sr.UnknownValueError:
    print('✗ Could not understand audio')
except sr.RequestError as e:
    print(f'✗ Speech recognition service error: {e}')
except Exception as e:
    print(f'✗ Error: {e}')
    print(f'Error type: {type(e).__name__}')