
def get_chatbot_reply(user_input):
    t = user_input.lower()
    if any(k in t for k in ['breast','lump','nipple']):
        return ('If you found a lump: schedule clinical exam and imaging (mammogram/ultrasound). Seek a breast specialist. This is demo guidance only.')
    if any(k in t for k in ['rash','skin','itch','mole','melanoma']):
        return ('For skin issues: keep area clean and avoid sun exposure. If lesion changes, consult dermatologist.')
    if any(k in t for k in ['fever','pain','bleeding','severe']):
        return 'Severe symptoms need urgent care. Visit the nearest emergency department.'
    if 'tips' in t or 'prevent' in t:
        return ('Prevention tips: balanced diet, exercise, avoid tobacco, and follow screening guidelines.')
    if 'doctor' in t or 'specialist' in t:
        return ('Nearby specialists (demo):\n1) City General Hospital - Oncology\n2) St Mary\'s Clinic - Breast Specialist')
    if 'hello' in t or 'hi' in t:
        return 'Hi — I am AI Health Companion demo assistant. Upload an image or describe symptoms.'
    return ('Demo assistant only. Not a medical device. For accurate diagnosis consult a clinician.')
