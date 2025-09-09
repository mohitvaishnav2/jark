from recognizer.face_recognizer import recognize_face
from order_manager import take_order, speak

print("[LOG] Starting face recognition...")

customer_name, user_type, gender = recognize_face()
print(f"[LOG] Name: {customer_name}, User Type: {user_type}, Gender: {gender}")

if not customer_name:
    speak("Sorry, I couldn't detect you. Please try again.")
else:
    # NOTE: face_recognizer already did mood-based greeting.
    # So we don't repeat a long greeting here.
    take_order(customer_name, gender=gender)
