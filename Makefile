.NOTPARALLEL:
PYTHON ?= python3
.DEFAULT_GOAL := all
.PHONY: all video picture audio stills hooks test check voice

all: video hooks check

picture:
	$(PYTHON) -m src.render

audio:
	$(PYTHON) -m src.sound

video: picture audio
	$(MAKE) mux

.PHONY: mux
mux:
	ffmpeg -loglevel error -y -i output/picture.mp4 -i output/audio.m4a -map 0:v:0 -map 1:a:0 -c copy -movflags +faststart output/phantomstau.mp4

stills:
	$(PYTHON) -m src.render --stills

hooks:
	$(PYTHON) -m src.hooks

test:
	$(PYTHON) -m unittest discover -s tests -v

check: test
	$(PYTHON) -m src.check

voice:
	$(PYTHON) -m src.voice
	$(PYTHON) -m src.voice --alternate
