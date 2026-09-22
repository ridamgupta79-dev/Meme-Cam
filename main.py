import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    max_num_hands=2,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

reactions = {
    "prayer": cv2.imread("reactions/satyam mata.jpeg"),
    "shocked": cv2.imread("reactions/shocked.jpg"),
    "shhh": cv2.imread("reactions/ssshh.jpeg"),
    "kiss": cv2.imread("reactions/horse.png"),
    "dance": cv2.imread("reactions/dance.jpeg"),
    "fist": cv2.imread("reactions/sharad.jpeg"),
    "v_sign": cv2.imread("reactions/shunakshi.jpeg"),
    "yo": cv2.imread("reactions/pranab_yo.jpeg")
}

for name, image in reactions.items():
    if image is None:
        print(f"Could not load {name} reaction.")
        exit()


def show_reaction_on_face(frame, reaction_image, face_landmarks):
    """Place a reaction image over/around the detected face with better sizing."""
    frame_height, frame_width = frame.shape[:2]

    xs = [landmark.x for landmark in face_landmarks.landmark]
    ys = [landmark.y for landmark in face_landmarks.landmark]

    min_x = max(0, int(min(xs) * frame_width))
    max_x = min(frame_width, int(max(xs) * frame_width))
    min_y = max(0, int(min(ys) * frame_height))
    max_y = min(frame_height, int(max(ys) * frame_height))

    face_width = max_x - min_x
    face_height = max_y - min_y

    if face_width <= 0 or face_height <= 0:
        return

    # Make the reaction roughly the size of the face, rather than a fixed 250x250.
    overlay_width = max(120, int(face_width * 1.15))
    overlay_height = max(120, int(face_height * 1.15))

    # Keep very large reactions from taking over the whole camera.
    overlay_width = min(overlay_width, int(frame_width * 0.55))
    overlay_height = min(overlay_height, int(frame_height * 0.55))

    reaction_resized = cv2.resize(
        reaction_image,
        (overlay_width, overlay_height),
        interpolation=cv2.INTER_AREA
    )
    reaction_resized = cv2.flip(reaction_resized, 1)

    center_x = (min_x + max_x) // 2
    center_y = (min_y + max_y) // 2

    # Slightly above the face center so the reaction feels attached to the head.
    x1 = center_x - overlay_width // 2
    y1 = center_y - int(overlay_height * 0.58)

    x2 = x1 + overlay_width
    y2 = y1 + overlay_height

    src_x1 = max(0, -x1)
    src_y1 = max(0, -y1)
    src_x2 = overlay_width - max(0, x2 - frame_width)
    src_y2 = overlay_height - max(0, y2 - frame_height)

    dst_x1 = max(0, x1)
    dst_y1 = max(0, y1)
    dst_x2 = min(frame_width, x2)
    dst_y2 = min(frame_height, y2)

    if src_x1 >= src_x2 or src_y1 >= src_y2:
        return

    overlay = reaction_resized[src_y1:src_y2, src_x1:src_x2]

    # PNG images with an alpha channel are blended naturally.
    if overlay.shape[2] == 4:
        alpha = overlay[:, :, 3:4].astype(float) / 255.0
        overlay_rgb = overlay[:, :, :3].astype(float)
        background = frame[dst_y1:dst_y2, dst_x1:dst_x2].astype(float)

        blended = (
            overlay_rgb * alpha
            + background * (1.0 - alpha)
        )

        frame[dst_y1:dst_y2, dst_x1:dst_x2] = blended.astype("uint8")
    else:
        frame[dst_y1:dst_y2, dst_x1:dst_x2] = overlay

camera = cv2.VideoCapture(0)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

MOUTH_OPEN_THRESHOLD = 0.02
PRAYER_THRESHOLD = 0.30
DANCE_THRESHOLD = 0.70
FINGER_LIP_THRESHOLD = 0.03
KISS_THRESHOLD = 0.15

MOUTH_REQUIRED_FRAMES = 3
PRAYER_REQUIRED_FRAMES = 3
DANCE_REQUIRED_FRAMES = 3
FINGER_LIP_REQUIRED_FRAMES = 3
FIST_REQUIRED_FRAMES = 3
KISS_REQUIRED_FRAMES = 3
V_REQUIRED_FRAMES = 3
YO_REQUIRED_FRAMES = 3

reaction_active = False
prayer_detected = False
dance_detected = False
finger_lip_detected = False
fist_detected = False
kiss_detected = False
v_detected = False
yo_detected = False

mouth_open_frames = 0
prayer_frames = 0
dance_frames = 0
finger_lip_frames = 0
fist_frames = 0
kiss_frames = 0
v_frames = 0
yo_frames = 0


previous_time = 0

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

while True:
    success, frame = camera.read()

    if not success:
        print("Could not access the camera.")
        break

    # frame = cv2.flip(frame, 1)

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb_frame)
    hand_results = hands.process(rgb_frame)

    prayer_detected = False
    dance_detected = False
    finger_lip_detected = False
    fist_detected = False
    kiss_detected = False
    v_detected = False
    yo_detected = False
    current_face_landmarks = None

    if hand_results.multi_hand_landmarks:

        wrist_positions = []

        for hand_landmarks in hand_results.multi_hand_landmarks:

            wrist = hand_landmarks.landmark[0]
            wrist_positions.append((wrist.x, wrist.y))


        if len(wrist_positions) == 2:

            x1, y1 = wrist_positions[0]
            x2, y2 = wrist_positions[1]

            hand_distance = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

            if hand_distance < PRAYER_THRESHOLD:
                prayer_frames += 1
            else:
                prayer_frames = 0

            if prayer_frames >= PRAYER_REQUIRED_FRAMES:
                prayer_detected = True

            if hand_distance > DANCE_THRESHOLD:
                dance_frames += 1
            else:
                dance_frames = 0

            if dance_frames >= DANCE_REQUIRED_FRAMES:
                dance_detected = True

        else:
            prayer_frames = 0
            dance_frames = 0

        for index, hand_landmarks in enumerate(hand_results.multi_hand_landmarks):

            index_tip = hand_landmarks.landmark[8]
            index_pip = hand_landmarks.landmark[6]

            middle_tip = hand_landmarks.landmark[12]
            middle_pip = hand_landmarks.landmark[10]

            ring_tip = hand_landmarks.landmark[16]
            ring_pip = hand_landmarks.landmark[14]

            pinky_tip = hand_landmarks.landmark[20]
            pinky_pip = hand_landmarks.landmark[18]

            index_extended = index_tip.y < index_pip.y
            middle_extended = middle_tip.y < middle_pip.y

            ring_folded = ring_tip.y > ring_pip.y
            pinky_folded = pinky_tip.y > pinky_pip.y

            finger_separation = (
                (middle_tip.x - index_tip.x) ** 2
                + (middle_tip.y - index_tip.y) ** 2
            ) ** 0.5

            if (
                index_extended
                and middle_extended
                and ring_folded
                and pinky_folded
                and finger_separation > 0.08
            ):
                v_frames += 1
            else:
                v_frames = 0

            if v_frames >= V_REQUIRED_FRAMES:
                v_detected = True

            index_extended_yo = index_tip.y < index_pip.y
            pinky_extended_yo = pinky_tip.y < pinky_pip.y
            middle_folded_yo = middle_tip.y > middle_pip.y
            ring_folded_yo = ring_tip.y > ring_pip.y

            if (
                index_extended_yo
                and pinky_extended_yo
                and middle_folded_yo
                and ring_folded_yo
            ):
                yo_frames += 1
            else:
                yo_frames = 0

            if yo_frames >= YO_REQUIRED_FRAMES:
                yo_detected = True

            handedness = hand_results.multi_handedness[index]
            hand_label = handedness.classification[0].label

            if hand_label == "Right":

                index_folded = index_tip.y > index_pip.y
                middle_folded = middle_tip.y > middle_pip.y
                ring_folded = ring_tip.y > ring_pip.y
                pinky_folded = pinky_tip.y > pinky_pip.y

                if (
                    index_folded
                    and middle_folded
                    and ring_folded
                    and pinky_folded
                ):
                    fist_frames += 1
                else:
                    fist_frames = 0

                if fist_frames >= FIST_REQUIRED_FRAMES:
                    fist_detected = True

    else:
        prayer_frames = 0
        dance_frames = 0
        fist_frames = 0
        v_frames = 0
        yo_frames = 0

    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:
            current_face_landmarks = face_landmarks


            mouth_top = face_landmarks.landmark[13]
            mouth_bottom = face_landmarks.landmark[14]

            mouth_left = face_landmarks.landmark[61]
            mouth_right = face_landmarks.landmark[291]

            mouth_opening = abs(mouth_bottom.y - mouth_top.y)

            mouth_width = abs(mouth_right.x - mouth_left.x)

            mouth_center_x = (mouth_left.x + mouth_right.x) / 2
            mouth_center_y = (mouth_left.y + mouth_right.y) / 2

            lip_center_distance = (
                (mouth_top.x - mouth_center_x) ** 2
                + (mouth_top.y - mouth_center_y) ** 2
            ) ** 0.5

            kiss_value = lip_center_distance / max(mouth_width, 0.001)

            if mouth_opening > MOUTH_OPEN_THRESHOLD:
                mouth_open_frames += 1
            else:
                mouth_open_frames = 0

            if mouth_open_frames >= MOUTH_REQUIRED_FRAMES:
                mouth_status = "MOUTH OPEN"
                reaction_active = True
            else:
                mouth_status = "MOUTH CLOSED"
                reaction_active = False

            if hand_results.multi_hand_landmarks:

                closest_distance = 1.0

                for hand_landmarks in hand_results.multi_hand_landmarks:

                    index_finger = hand_landmarks.landmark[8]

                    upper_lip_distance = (
                        (index_finger.x - mouth_top.x) ** 2
                        + (index_finger.y - mouth_top.y) ** 2
                    ) ** 0.5

                    lower_lip_distance = (
                        (index_finger.x - mouth_bottom.x) ** 2
                        + (index_finger.y - mouth_bottom.y) ** 2
                    ) ** 0.5

                    closest_distance = min(
                        closest_distance,
                        upper_lip_distance,
                        lower_lip_distance
                    )

                finger_lip_distance = closest_distance

                if finger_lip_distance < FINGER_LIP_THRESHOLD:
                    finger_lip_frames += 1
                else:
                    finger_lip_frames = 0

                if finger_lip_frames >= FINGER_LIP_REQUIRED_FRAMES:
                    finger_lip_detected = True

            else:
                finger_lip_frames = 0
                finger_lip_detected = False

            if kiss_value > KISS_THRESHOLD:
                kiss_frames += 1
            else:
                kiss_frames = 0

            if kiss_frames >= KISS_REQUIRED_FRAMES:
                kiss_detected = True
            else:
                kiss_detected = False


            


    else:

        reaction_active = False
        mouth_open_frames = 0
        finger_lip_frames = 0
        kiss_frames = 0
        finger_lip_detected = False
        kiss_detected = False

    current_reaction = "READY"

    if prayer_detected:
        current_reaction = "PRAYER"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["prayer"],
                current_face_landmarks
            )

    elif finger_lip_detected:
        current_reaction = "SHHH"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["shhh"],
                current_face_landmarks
            )

    elif fist_detected:
        current_reaction = "FIST"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["fist"],
                current_face_landmarks
            )

    elif v_detected:
        current_reaction = "V SIGN"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["v_sign"],
                current_face_landmarks
            )

    elif yo_detected:
        current_reaction = "YO"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["yo"],
                current_face_landmarks
            )

    elif dance_detected:
        current_reaction = "DANCE"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["dance"],
                current_face_landmarks
            )

    elif kiss_detected:
        current_reaction = "KISS"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["kiss"],
                current_face_landmarks
            )

    elif reaction_active:
        current_reaction = "SHOCKED"


        if current_face_landmarks is not None:
            show_reaction_on_face(
                frame,
                reactions["shocked"],
                current_face_landmarks
            )

    cv2.imshow("Meme Cam", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
face_mesh.close()
hands.close()
cv2.destroyAllWindows()