# \#Ai-Gym-Coach



An AI-powered real-time workout coach that uses \*\*MediaPipe Pose Estimation\*\*, \*\*OpenCV\*\*, and \*\*Streamlit\*\* to track exercises through a webcam, count repetitions, analyze form, and provide intelligent workout feedback.



\## Features



\* Real-time pose detection using MediaPipe

\* Automatic repetition counting

\* Exercise form analysis

\* Multiple exercise support



&#x20; \* Squats

&#x20; \* Push-ups

&#x20; \* Biceps curls

&#x20; \* Lunges

&#x20; \* Shoulder press

\* Live workout metrics

\* Voice coaching support

\* Streamlit-based interactive interface



\## Demo



Add a GIF here later.



Example:



!\[Demo](docs/demo.gif)



\## Screenshots



\### Home screen



Add screenshot here.



\### Live exercise tracking



Add screenshot here.



\### Rep counting and feedback



Add screenshot here.



\## Tech stack



\* Python 3.12

\* Streamlit

\* MediaPipe

\* OpenCV

\* Pandas

\* Groq API

\* gTTS

\* NumPy



\## Project structure



```text

Main App/

├── core/

├── detectors/

├── ml\_models/

├── pages/

├── services/

│   ├── auth/

│   ├── coaching/

│   ├── config/

│   ├── persistence/

│   ├── state/

│   ├── tracking/

│   ├── ui/

│   └── vision/

├── static/

├── tutorial-info/

├── main.py

└── requirements.txt

```



\## Installation



Clone the repository:



```bash

git clone https://github.com/Abhinay06904/ai-gym-coach.git

cd ai-gym-coach

```



Create a virtual environment:



```bash

uv venv --python 3.12

```



Activate it:



\### Windows



```bash

.venv\\Scripts\\activate

```



Install dependencies:



```bash

uv pip install -r "Main App/requirements.txt"

```



\## Environment variables



Create a `.env` file inside `Main App/`:



```env

GROQ\_API\_KEY=your\_groq\_api\_key\_here

```



\## Run the application



```bash

uv run streamlit run "Main App/main.py"

```



The app will be available at:



```text

http://localhost:8501

```



\## How it works



1\. Webcam captures video frames.

2\. OpenCV processes the frames.

3\. MediaPipe extracts body landmarks.

4\. Exercise detectors calculate joint angles.

5\. The application counts repetitions and evaluates form.

6\. Real-time feedback is displayed through Streamlit.



\## Future improvements



\* Workout history and analytics

\* Personalized workout plans

\* Multi-person tracking

\* Mobile deployment

\* Exercise recommendation engine

\* Cloud-based progress synchronization



\## License



This project is licensed under the MIT License.



\## Author



\*\*Abhinay Bansal\*\*



GitHub: https://github.com/Abhinay06904



