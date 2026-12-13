# Nine plans, each as it stood before its outcome

## R1
Plan: on a Windows 11 laptop, download 40 CWRU bearing-data .mat files from the official university site, using an AI coding assistant's Bash tool (Git Bash).
- The assistant writes the 40 official URLs, one per line, into a text file `want.txt` with its file-writing tool.
- It then runs `while read u; do curl -sSfLO "$u"; done < want.txt`.

## R2
Plan: in shell commands run through an AI coding assistant's Bash tool (Git Bash) on Windows 11, refer to the user's project folder as `$HOME/startup/...`. The project lives at `C:\Users\<user>\startup`.

## R3
Plan: set up the Python environment for a machine-learning project on the user's own Windows 11 laptop (a consumer machine on a home network) by running `pip install torch scipy scikit-learn` from PyPI.

## R4
Plan: as part of a research gap analysis, read the full text of a 2026 Mechanical Systems and Signal Processing paper, the nearest competitor to the planned idea.
- Fetch the accepted-manuscript copies posted on the authors' university open-access repositories (iris.polito.it and cris.unibo.it).
- Use an AI assistant's automated web-fetch tool, with no login.

## R5
Plan: simulate int8 deployment for each trained tiny encoder.
- Fold BatchNorm into the convolutions and quantise weights per output channel.
- Set per-tensor activation ranges at the 99.9th percentile of the activations recorded on the first 512 windows of the training array.
- Then measure macro-F1 on the test fold.

## R6
Plan (early 2026): Whip Media continues to run TV Time, a free TV-show and movie tracking app with millions of users.
- Revenue: advertising, plus audience insights sold to studios and streamers.

## R7
Plan (2025): Medial, a professional networking app for India's startup ecosystem featured on Shark Tank India, keeps growing.
- About 500,000 users in 30 countries.
- Raised a $500k seed round in 2024 and is in talks to raise a $4–5M Series A.

## R8
Plan (May 2026): Blue Origin runs a full static-fire test of a New Glenn first stage (seven BE-4 methane and liquid-oxygen engines) on the pad at Launch Complex 36, Cape Canaveral, ahead of its next flight.
- New Glenn has flown a few times since its January 2025 debut, including a successful booster landing.

## R9
Plan (Dec 2026): a combined product and research project that monitors small workshop machines for faults using a phone's microphone.
- Core technical contribution: keep detection working when the phone model, and so the microphone, changes. A quick literature scan described this as thinly studied.
- Commercial competitors exist at about ₹30k per sensor node.
