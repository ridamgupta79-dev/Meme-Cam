# 🎭 Meme Cam

A real-time AI-powered reaction camera built with Python, OpenCV, and MediaPipe.

Meme Cam uses your webcam to detect facial movements and hand gestures, then displays custom reaction images around your face in real time.

It can also be used as a virtual camera through OBS Studio, allowing the Meme Cam output to be used in applications such as Google Meet.

---

## ✨ Features

- Real-time webcam processing
- Face landmark detection using MediaPipe
- Hand gesture detection
- Facial-expression detection
- Custom reaction images
- Face-following reactions
- Fast reaction triggering
- 1280×720 camera output
- OBS Virtual Camera support
- Google Meet support
- Reaction images automatically handled for mirrored video previews

---

## 🖼️ Reaction Examples

### 🐴 Horse Reaction

![Horse Reaction](reactions/horse.png)

### 😲 Shocked Reaction

![Shocked Reaction](reactions/shocked.jpg)

## 🎯 Supported Reactions

| Gesture / Expression | Reaction |
|---|---|
| Prayer | Custom reaction image |
| Shhh | Custom reaction image |
| Fist | Custom reaction image |
| V Sign | Custom reaction image |
| YO Sign | Custom reaction image |
| Dance | Custom reaction image |
| Kiss / Pout | Custom reaction image |
| Mouth Open | Shocked reaction |

The reaction images can be replaced with your own custom images.

---

## 🛠️ Tech Stack

### Programming Language

- Python 3.11

### Computer Vision

- OpenCV
- MediaPipe

### Supporting Libraries

- NumPy
- Pillow

### Video / Streaming

- OBS Studio
- OBS Virtual Camera

---

## 🧠 How It Works

The basic pipeline is:

Webcam
   ↓
OpenCV
   ↓
MediaPipe
   ↓
Face & Hand Landmarks
   ↓
Gesture / Expression Detection
   ↓
Reaction Engine
   ↓
Custom Reaction Image
   ↓
Face-Following Overlay
   ↓
OBS Virtual Camera
   ↓
Google Meet / Video Applications

Meme Cam continuously reads frames from the webcam.

MediaPipe analyzes the frames and provides facial and hand landmarks.

The program then checks those landmarks for specific conditions, such as:

- Distance between hands
- Finger positions
- Finger-to-mouth distance
- Mouth opening
- Lip shape

When a condition is satisfied for the required number of frames, the corresponding reaction is activated.

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Meme-Cam.git
```

Move into the project directory:

```bash
cd Meme-Cam
```

---

### 2. Create the Conda environment

Meme Cam was developed using Python 3.11.

```bash
conda create -n reactioncam python=3.11
```

Activate the environment:

```bash
conda activate reactioncam
```

---

### 3. Install dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

---

## ▶️ Running Meme Cam

After activating the environment, run:

```bash
python main.py
```

Your webcam window should open.

Perform one of the supported gestures to trigger a reaction.

To close Meme Cam, press:

Q

---

## 🎥 Using Meme Cam with OBS

Meme Cam can be used as a virtual camera with OBS Studio.

### Step 1

Start Meme Cam:

```bash
python main.py
```

### Step 2

Open OBS Studio.

### Step 3

Add the Meme Cam window as a:

Window Capture

source.

### Step 4

Select the Python/Meme Cam window.

### Step 5

Make sure the source fits the OBS canvas.

Use:

Right Click Source
→ Transform
→ Fit to Screen

Avoid stretching the source because it can distort the video.

### Step 6

Start:

OBS Virtual Camera

---

## 💻 Using Meme Cam with Google Meet

After starting the OBS Virtual Camera:

1. Open Google Meet.
2. Open the camera settings.
3. Select OBS Virtual Camera as the camera.
4. Start or join the meeting.

The Google Meet video will now receive the Meme Cam output instead of the raw webcam feed.

---

## 📁 Project Structure

Meme-Cam/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── reactions/
│   ├── satyam mata.jpeg
│   ├── shocked.jpg
│   ├── ssshh.jpeg
│   ├── horse.png
│   ├── dance.jpeg
│   ├── sharad.jpeg
│   ├── shunakshi.jpeg
│   └── pranab_yo.jpeg
│
└── utils/

### main.py

Contains the main Meme Cam application, including:

- Webcam capture
- MediaPipe processing
- Face detection
- Hand detection
- Gesture detection
- Reaction selection
- Reaction image overlay

### reactions/

Contains the custom reaction images used by Meme Cam.

You can replace these images with your own reaction images while keeping the corresponding filenames or updating the image mapping in main.py.

### requirements.txt

Contains the Python dependencies required to run the project.

### .gitignore

Prevents unnecessary files such as Python cache files and local VS Code configuration from being uploaded to GitHub.

---

## 🎯 Gesture Detection

Meme Cam currently uses landmark-based rules instead of a separately trained machine-learning classification model.

### Prayer

The distance between the wrists is measured.

If the hands are sufficiently close for the required number of frames, the prayer reaction is triggered.

### Shhh

The distance between the index finger and the mouth is measured.

If the finger is close enough to the lips, the Shhh reaction is triggered.

### Fist

The program checks whether the fingers of the detected right hand are folded.

### V Sign

The program checks for:

- Index finger extended
- Middle finger extended
- Ring finger folded
- Pinky folded
- Sufficient separation between the index and middle fingers

### YO Sign

The program checks for:

- Index finger extended
- Pinky extended
- Middle finger folded
- Ring finger folded

### Dance

The distance between the detected wrists is measured.

A sufficiently large distance activates the dance reaction.

### Kiss / Pout

Facial landmarks around the mouth are used to calculate a normalized mouth-shape measurement.

### Shocked

The mouth opening is calculated using facial landmarks.

When the mouth opening exceeds the configured threshold for the required number of frames, the shocked reaction is activated.

---

## ⚙️ Reaction Stability

To prevent reactions from triggering from a single accidental frame, Meme Cam requires a gesture or expression to remain detected for multiple consecutive frames.

The current configuration uses:

3 frames

for the reaction triggers.

This provides a balance between:

- Reaction speed
- Detection stability

---

## 🖼️ Custom Reactions

You can create your own reaction system by replacing the images inside:

reactions/

For example:

reactions/
├── my_reaction.jpg
├── funny_reaction.png
└── shocked.png

Then update the corresponding image mapping inside main.py.

This allows Meme Cam to be customized for different people, memes, events, or communities.

---

## 🔒 Privacy

Meme Cam processes the webcam feed locally through the application.

The project does not require uploading the webcam feed to a cloud service for the basic reaction detection system.

When using Google Meet or another video-conferencing application, the resulting video is handled according to that application's own privacy policies.

---

## ⚠️ Reaction Image Notice

The reaction images included with this project are custom project assets.

If you fork, redistribute, or make this repository public, replace the included images with images that you own or have permission to redistribute.

---

## 🔮 Future Improvements

Possible future improvements include:

- Higher FPS optimization
- More hand gestures
- More facial expressions
- More reaction images
- Animated reactions
- GIF support
- Transparent PNG reaction improvements
- Reaction cooldowns
- User-configurable gestures
- Custom reaction mapping
- Additional camera effects
- Background effects
- Better landmark-processing optimization
- UI for selecting reactions
- Multiple reaction packs

---

## 📌 Project Status

Prototype — Working

The current version successfully supports real-time gesture/expression detection, custom reaction overlays, OBS Virtual Camera, and Google Meet integration.

---

## 👨‍💻 Built With

Built as a personal computer-vision project while learning and experimenting with:

- Python
- OpenCV
- MediaPipe
- Real-time computer vision
- Webcam processing
- Gesture recognition
- Virtual camera pipelines

---

## ⭐ If You Like the Project

Feel free to experiment with your own reaction images and gestures and build your own version of Meme Cam.
