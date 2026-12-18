# Final project

Emotion Detection using the IBM Watson NLP service and Flask.

This is an AI-assisted practice implementation of the IBM Skills Network exercise, developed and tested in the Skills Network Theia Lab. The Watson endpoint is accessible only inside the lab. Review and understand the implementation before making any assessment submission.

## Run in the lab

```bash
python3 -m pip install -r requirements.txt
python3 test_emotion_detection.py
python3 -m pylint server.py
python3 server.py
```

Open port 5000 with the Skills Network toolbox. Enter text and run the analysis. The five emotion scores and dominant emotion are shown; a blank input displays "Invalid text! Please try again!".

Verified in the lab: all five unit tests passed, PyLint reported 10.00/10 for server.py, and the interface showed the expected result for both the positive example and a blank input.
