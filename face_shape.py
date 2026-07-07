import cv2
import mediapipe as mp

mp_face_mesh = mp.solutions.face_mesh

def detect_face_shape(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return "Unknown"

    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    with mp_face_mesh.FaceMesh(
        static_image_mode=True,
        max_num_faces=1,
        refine_landmarks=True
    ) as face_mesh:

        results = face_mesh.process(rgb)

        if not results.multi_face_landmarks:
            return "Unknown"

        landmarks = results.multi_face_landmarks[0].landmark

        # Face width
        left = landmarks[234]
        right = landmarks[454]

        face_width = abs(right.x - left.x)

        # Face height
        top = landmarks[10]
        bottom = landmarks[152]

        face_height = abs(bottom.y - top.y)

        ratio = face_height / face_width

        if ratio > 1.55:
            return "Oval"
        elif ratio > 1.40:
            return "Heart"
        elif ratio > 1.20:
            return "Round"
        else:
            return "Square"