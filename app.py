from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from PIL import Image
import pygame
import os
import glob

app = Flask(__name__)
pygame.mixer.init()

MAPS_DIR = "/home/pi/battlemaps/maps/"
SOUNDS_DIR = "/home/pi/battlemaps/sounds/"

def get_files(directory):
    return sorted([f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))])

@app.route('/')
def index():
    maps = get_files(MAPS_DIR)
    sounds = get_files(SOUNDS_DIR)
    return render_template('index.html', maps=maps, sounds=sounds)

@app.route('/show_map/<map_name>')
def show_map(map_name):
    img = Image.open(os.path.join(MAPS_DIR, map_name))
    img.show()  # À adapter selon ton écran LCD
    return redirect(url_for('index'))

@app.route('/play_sound/<sound_name>')
def play_sound(sound_name):
    pygame.mixer.music.load(os.path.join(SOUNDS_DIR, sound_name))
    pygame.mixer.music.play()
    return redirect(url_for('index'))

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'map' in request.files and request.files['map'].filename != '':
        f = request.files['map']
        f.save(os.path.join(MAPS_DIR, f.filename))
    if 'sound' in request.files and request.files['sound'].filename != '':
        f = request.files['sound']
        f.save(os.path.join(SOUNDS_DIR, f.filename))
    return redirect(url_for('index'))

@app.route('/delete', methods=['POST'])
def delete_file():
    if 'map' in request.form:
        os.remove(os.path.join(MAPS_DIR, request.form['map']))
    if 'sound' in request.form:
        os.remove(os.path.join(SOUNDS_DIR, request.form['sound']))
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=1312, debug=True)