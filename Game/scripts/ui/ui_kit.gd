class_name UiKit
## Shared fonts, colours and small widget builders so every screen looks the same.

const HEADING := preload("res://assets/fonts/heading_im_fell_english_sc.ttf")
const BODY := preload("res://assets/fonts/body_jersey15.ttf")
const SMALL := preload("res://assets/fonts/small_tiny5.ttf")

const INK := Color("eae4f2")
const MUTED := Color("a79bbd")
const DIM := Color("6d6284")
const ACCENT := Color("d9b98a")
const PANEL := Color(0.106, 0.086, 0.157, 0.94)
const LINE := Color("6f6189")


static func label(text: String, font: Font = BODY, size := 16, color := INK) -> Label:
	var l := Label.new()
	l.text = text
	style(l, font, size, color)
	return l


static func style(c: Control, font: Font, size: int, color := INK) -> void:
	c.add_theme_font_override("font", font)
	c.add_theme_font_size_override("font_size", size)
	c.add_theme_color_override("font_color", color)
	c.add_theme_color_override("font_outline_color", Color("1b1628"))


static func box(bg := PANEL, border := LINE, margin := 6) -> StyleBoxFlat:
	var s := StyleBoxFlat.new()
	s.bg_color = bg
	s.border_color = border
	s.set_border_width_all(1)
	s.set_content_margin_all(margin)
	s.anti_aliasing = false
	return s


static func panel() -> PanelContainer:
	var p := PanelContainer.new()
	p.add_theme_stylebox_override("panel", box())
	return p


static func button(text: String, font: Font = BODY, size := 16) -> Button:
	var b := Button.new()
	b.text = text
	b.alignment = HORIZONTAL_ALIGNMENT_LEFT
	style(b, font, size)
	var empty := StyleBoxEmpty.new()
	empty.content_margin_left = 6
	empty.content_margin_right = 6
	var lit := StyleBoxFlat.new()
	lit.bg_color = Color(0.55, 0.47, 0.72, 0.28)
	lit.content_margin_left = 6
	lit.content_margin_right = 6
	for s in ["normal", "disabled"]:
		b.add_theme_stylebox_override(s, empty)
	for s in ["hover", "pressed", "focus", "hover_pressed"]:
		b.add_theme_stylebox_override(s, lit)
	b.add_theme_color_override("font_hover_color", Color.WHITE)
	b.add_theme_color_override("font_focus_color", Color.WHITE)
	b.add_theme_color_override("font_pressed_color", ACCENT)
	b.add_theme_color_override("font_disabled_color", DIM)
	b.mouse_entered.connect(func() -> void:
		if not b.disabled and b.focus_mode != Control.FOCUS_NONE:
			b.grab_focus())
	b.focus_entered.connect(func() -> void: Audio.play("ui_move", 0.0))
	return b


static func slider(value: float, on_change: Callable) -> HSlider:
	var s := HSlider.new()
	s.min_value = 0.0
	s.max_value = 1.0
	s.step = 0.1
	s.value = value
	s.custom_minimum_size = Vector2(110, 14)
	s.size_flags_vertical = Control.SIZE_SHRINK_CENTER
	var track := StyleBoxFlat.new()
	track.bg_color = Color("3a3150")
	track.content_margin_top = 2
	track.content_margin_bottom = 2
	var fill := track.duplicate()
	fill.bg_color = Color("9a86bd")
	s.add_theme_stylebox_override("slider", track)
	s.add_theme_stylebox_override("grabber_area", fill)
	s.add_theme_stylebox_override("grabber_area_highlight", fill)
	for pair in [["grabber", INK], ["grabber_highlight", ACCENT], ["grabber_disabled", DIM]]:
		var img := Image.create(5, 11, false, Image.FORMAT_RGBA8)
		img.fill(pair[1])
		s.add_theme_icon_override(pair[0], ImageTexture.create_from_image(img))
	s.value_changed.connect(on_change)
	s.mouse_entered.connect(func() -> void: s.grab_focus())
	return s
