extends Node
## Small sound helper: Audio.play("hit"), Audio.music("music_room").

const DIR := "res://assets/audio/"
## Louder or softer than the file, in decibels.
const LOUD := {"wind": -11.0}
var _pool: Array[AudioStreamPlayer] = []
var _sounds := {}
var _music: AudioStreamPlayer
var _current := ""
var _sky: AudioStreamPlayer          # rain, a loop
var _thunder: AudioStreamPlayer
var _sky_now := ""


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	for i in 10:
		var p := AudioStreamPlayer.new()
		p.bus = "SFX"
		add_child(p)
		_pool.append(p)
	_music = AudioStreamPlayer.new()
	_music.bus = "Music"
	add_child(_music)
	_sky = AudioStreamPlayer.new()
	_thunder = AudioStreamPlayer.new()
	for p: AudioStreamPlayer in [_sky, _thunder]:
		p.bus = "Weather"
		add_child(p)


func play(sound: String, pitch_jitter := 0.06) -> void:
	if not _sounds.has(sound):      # from the disk only once
		_sounds[sound] = load(DIR + sound + ".wav")
	var stream: AudioStream = _sounds[sound]
	if stream == null:
		return
	for p in _pool:
		if not p.playing:
			p.stream = stream
			p.pitch_scale = randf_range(1.0 - pitch_jitter, 1.0 + pitch_jitter)
			p.play()
			return


func music(track: String) -> void:
	if track == _current:
		return
	_current = track
	if track == "":
		_music.stop()
		return
	var stream: AudioStreamOggVorbis = load(DIR + track + ".ogg")
	stream.loop = true
	_music.stream = stream
	_music.play()


## The sound of the weather: "rain", "storm" or "" for nothing. Own bus, own volume in the settings.
func weather(track: String) -> void:
	if track == _sky_now:
		return
	_sky_now = track
	if track == "":
		_sky.stop()
		_thunder.stop()
		return
	var stream: AudioStreamOggVorbis = load(DIR + track + ".ogg")
	stream.loop = true
	_sky.stream = stream
	_sky.volume_db = float(LOUD.get(track, 0.0))
	_sky.play()


func thunder(sound: String) -> void:
	_thunder.stream = load(DIR + sound + ".wav")
	_thunder.pitch_scale = randf_range(0.88, 1.06)
	_thunder.play()


## Rain heard from inside a house.
func muffle(on: bool) -> void:
	AudioServer.set_bus_effect_enabled(AudioServer.get_bus_index("Weather"), 0, on)
	_sky.volume_db = float(LOUD.get(_sky_now, 0.0)) - (7.0 if on else 0.0)


## So you hear what the slider in the settings does when it does not rain.
func weather_sample() -> void:
	if _sky_now == "" and not _thunder.playing:
		thunder("thunder_far")
